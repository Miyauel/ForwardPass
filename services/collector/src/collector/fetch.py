"""
소스 수집기. sources.yaml 의 type 마다 핸들러 하나.

  rss              RSS/Atom 피드
  hn               Hacker News 프론트페이지 (Algolia API)
  hf_papers        Hugging Face Daily Papers (API)
  hf_models        Hugging Face 트렌딩 모델 (API)
  github_trending  GitHub Trending (HTML)
  github_releases  GitHub 저장소 릴리스 (Atom). 기본은 x.y.0 같은 주요 버전만
  trendshift       Trendshift (HTML)
  anthropic        Anthropic News (HTML)
  meta_ai          Meta AI Blog (HTML)

새 소스가 RSS 를 제공하면 rss 로 추가하고, 아니면 핸들러를 만들어 HANDLERS 에 등록한다.
"""

import calendar
import html
import re
from datetime import datetime, timedelta, timezone

import feedparser
import httpx
import yaml
from bs4 import BeautifulSoup

from . import config
from .models import Item

USER_AGENT = "Mozilla/5.0 (compatible; ForwardPassBot/0.1)"
_TAG_RE = re.compile(r"<[^>]+>")
# arXiv RSS 요약 앞에 붙는 "arXiv:2610.03872v1 Announce Type: new Abstract:" 제거
_ARXIV_PREFIX_RE = re.compile(r"^arXiv:\S+\s+Announce Type:\s*\S+\s+Abstract:\s*")

# keywords: ai 를 쓰면 이 목록으로 대체된다
AI_KEYWORDS = [
    "AI", "LLM", "GPT", "Claude", "Gemini", "Llama", "Qwen", "DeepSeek", "Mistral",
    "OpenAI", "Anthropic", "Codex", "Cursor", "agent", "agents", "agentic", "MCP", "RAG", "inference",
    "transformer", "diffusion", "embedding", "fine-tune", "fine-tuning", "model", "models",
    "machine learning", "deep learning", "neural", "prompt", "chatbot", "copilot",
    "인공지능", "생성형", "에이전트", "모델", "머신러닝", "딥러닝", "챗봇", "언어모델",
]


# ---------- 공통 ----------

def load_sources() -> list[dict]:
    with open(config.SOURCES_FILE, encoding="utf-8") as f:
        return [s for s in yaml.safe_load(f)["sources"] if s.get("enabled", True)]


def clean(text: str, limit: int = 500) -> str:
    text = html.unescape(_TAG_RE.sub(" ", text or ""))
    text = _ARXIV_PREFIX_RE.sub("", " ".join(text.split()))
    return text[:limit]


# keywords: ai-security 를 쓰면 이 목록으로 대체된다.
# 보안 매체용. 'model', 'agent' 처럼 보안 기사에도 흔한 단어는 빼고 AI 를 분명히 가리키는 말만 둔다
AI_SECURITY_KEYWORDS = [
    "AI", "LLM", "LLMs", "GPT", "ChatGPT", "Claude", "Gemini", "Copilot", "OpenAI", "Anthropic",
    "MCP", "AI agent", "AI agents", "agentic", "prompt injection", "jailbreak", "deepfake",
    "model poisoning", "data poisoning", "machine learning", "generative",
    "인공지능", "생성형", "딥페이크", "프롬프트", "AI 에이전트",
]


def _keyword_regex(keywords: list[str]) -> re.Pattern | None:
    if not keywords:
        return None
    if keywords == ["ai"]:
        keywords = AI_KEYWORDS
    elif keywords == ["ai-security"]:
        keywords = AI_SECURITY_KEYWORDS
    parts = []
    for k in keywords:
        k = re.escape(k)
        # 영문 키워드는 단어 단위로 매칭 ("AI" 가 "email" 에 걸리지 않게)
        parts.append(rf"\b{k}\b" if k.isascii() else k)
    return re.compile("|".join(parts), re.IGNORECASE)


def _cutoff() -> datetime:
    return datetime.now(timezone.utc) - timedelta(hours=config.MAX_AGE_HOURS)


def _item(src: dict, title: str, url: str, published: datetime | None = None, excerpt: str = "") -> Item:
    return Item(
        source=src["name"],
        title=clean(title, 300),
        url=url,
        published=published.isoformat() if published else None,
        excerpt=clean(excerpt),
        category=src.get("category", "news"),
    )


def _soup(client: httpx.Client, url: str) -> BeautifulSoup:
    resp = client.get(url)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def _to_datetime(parsed) -> datetime | None:
    """feedparser 의 UTC struct_time → datetime. 이상한 날짜(범위 밖 등)는 날짜 없음으로 본다."""
    if not parsed:
        return None
    try:
        return datetime.fromtimestamp(calendar.timegm(parsed), tz=timezone.utc)
    except (OverflowError, ValueError, OSError):
        return None


def _parse_date(text: str, fmt: str) -> datetime | None:
    try:
        return datetime.strptime(text.strip(), fmt).replace(tzinfo=timezone.utc)
    except ValueError:
        return None


# ---------- 핸들러 ----------

def fetch_rss(client: httpx.Client, src: dict) -> list[Item]:
    resp = client.get(src["url"])
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)

    items = []
    for entry in feed.entries:
        published = _to_datetime(entry.get("published_parsed") or entry.get("updated_parsed"))
        # RSS 는 날짜가 있어야 정상이다. 날짜·제목이 깨진 항목은 최신인지 알 수 없어 버린다
        if not published or not entry.get("title", "").strip() or published < _cutoff():
            continue
        item_src = src
        if src.get("source_from_tag") and entry.get("tags"):
            # 여러 서브레딧을 한 번에 받는 Reddit 피드: 항목마다 원래 서브레딧을 출처로 남긴다
            item_src = {**src, "name": f"r/{entry['tags'][0].get('term', '')}"}
        items.append(_item(item_src, entry.get("title", ""), entry.get("link", ""), published, entry.get("summary", "")))
    return items


def fetch_hn(client: httpx.Client, src: dict) -> list[Item]:
    resp = client.get("https://hn.algolia.com/api/v1/search", params={"tags": "front_page", "hitsPerPage": 50})
    resp.raise_for_status()
    min_points = src.get("min_points", 0)

    items = []
    for hit in resp.json()["hits"]:
        if (hit.get("points") or 0) < min_points:
            continue
        hn_url = f"https://news.ycombinator.com/item?id={hit['objectID']}"
        excerpt = f"HN {hit.get('points', 0)}점, 댓글 {hit.get('num_comments', 0)}개. 토론: {hn_url}"
        published = datetime.fromtimestamp(hit["created_at_i"], tz=timezone.utc)
        items.append(_item(src, hit.get("title", ""), hit.get("url") or hn_url, published, excerpt))
    return items


def fetch_hf_papers(client: httpx.Client, src: dict) -> list[Item]:
    resp = client.get("https://huggingface.co/api/daily_papers", params={"limit": 50})
    resp.raise_for_status()
    papers = sorted(resp.json(), key=lambda p: p["paper"].get("upvotes", 0), reverse=True)

    items = []
    for p in papers:
        paper = p["paper"]
        published = datetime.fromisoformat(p["publishedAt"].replace("Z", "+00:00"))
        excerpt = f"upvotes {paper.get('upvotes', 0)}. {paper.get('summary', '')}"
        items.append(_item(src, paper["title"], f"https://huggingface.co/papers/{paper['id']}", published, excerpt))
    return items


def fetch_hf_models(client: httpx.Client, src: dict) -> list[Item]:
    resp = client.get("https://huggingface.co/api/models", params={"sort": "trendingScore", "limit": 30})
    resp.raise_for_status()

    items = []
    for m in resp.json():
        meta = [m.get("pipeline_tag"), m.get("library_name")]
        meta += [t for t in m.get("tags", []) if t.startswith(("base_model:", "license:")) and "adapter" not in t]
        excerpt = f"likes {m.get('likes', 0)}, downloads {m.get('downloads', 0)}. " + ", ".join(x for x in meta if x)
        # 트렌딩은 날짜 대신 중복 제거로 '새로 뜬' 모델만 남긴다
        items.append(_item(src, m["id"], f"https://huggingface.co/{m['id']}", None, excerpt))
    return items


def fetch_github_trending(client: httpx.Client, src: dict) -> list[Item]:
    soup = _soup(client, src.get("url", "https://github.com/trending?since=daily"))

    items = []
    for row in soup.select("article.Box-row"):
        repo = row.h2.a["href"].strip("/")
        desc = row.p.get_text(" ", strip=True) if row.p else ""
        lang = row.select_one("[itemprop=programmingLanguage]")
        stars = row.select_one("span.d-inline-block.float-sm-right")
        # 기간 스타만으로는 규모를 알 수 없어(하루 4천 스타인 17만 스타 저장소 등) 누적 스타·포크도 붙인다
        total = row.select_one('a[href$="/stargazers"]')
        forks = row.select_one('a[href$="/forks"]')
        meta = ", ".join(
            [x.get_text(" ", strip=True) for x in (lang, stars) if x]
            + [f"{label} {x.get_text(strip=True)}" for label, x in (("total stars", total), ("forks", forks)) if x]
        )
        # 채점 입력은 발췌 앞부분만 쓰므로 수치를 앞에 둔다 (설명이 길어도 잘리지 않게)
        items.append(_item(src, repo, f"https://github.com/{repo}", None, f"({meta}) {desc}" if meta else desc))
    return items


_VERSION_RE = re.compile(r"(\d+)\.(\d+)\.(\d+)$")
_PRERELEASE_RE = re.compile(r"(alpha|beta|rc|preview|nightly|dev)", re.I)


def fetch_github_releases(client: httpx.Client, src: dict) -> list[Item]:
    """
    GitHub 릴리스 Atom. 패치 릴리스가 매일 나오는 저장소가 많아 기본은 주요 버전(x.y.0)만 받는다.
    sources.yaml: repo: owner/name, name, releases: minor(기본) | all,
                  tag_prefix: 이 접두사로 시작하는 태그만 (같은 저장소의 다른 구성요소 릴리스 제외)
    """
    resp = client.get(f"https://github.com/{src['repo']}/releases.atom")
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)
    minor_only = src.get("releases", "minor") == "minor"

    items = []
    for entry in feed.entries:
        link = entry.get("link", "")
        tag = link.rsplit("/tag/", 1)[-1] if "/tag/" in link else entry.get("title", "")
        if _PRERELEASE_RE.search(tag):
            continue
        if src.get("tag_prefix") and not tag.startswith(src["tag_prefix"]):
            continue
        version = _VERSION_RE.search(tag)
        if minor_only and (not version or version.group(3) != "0"):
            continue
        published = _to_datetime(entry.get("updated_parsed") or entry.get("published_parsed"))
        if published and published < _cutoff():
            continue
        notes = entry.get("content", [{}])[0].get("value", "") or entry.get("summary", "")
        items.append(_item(src, f"{src['name']} {tag} 릴리스", link, published, notes))
    return items


def fetch_trendshift(client: httpx.Client, src: dict) -> list[Item]:
    soup = _soup(client, "https://trendshift.io/")

    items, seen = [], set()
    for a in soup.select("a[href^='/repositories/']"):
        repo = a.get_text(strip=True)
        if "/" not in repo or repo in seen:
            continue
        seen.add(repo)
        excerpt = f"Trendshift 트렌딩. https://trendshift.io{a['href']}"
        items.append(_item(src, repo, f"https://github.com/{repo}", None, excerpt))
    return items


def fetch_anthropic(client: httpx.Client, src: dict) -> list[Item]:
    """
    anthropic.com/news 의 카드(대표 기사·타일·목록 행)에서 제목·링크·날짜를 읽는다.
    클래스 이름은 빌드마다 바뀌는 해시라 쓰지 않고, 제목(h1~h4)을 감싼 링크와 같은 카드의 <time> 으로 찾는다.
    모델 출시 글은 /news/ 가 아닌 /claude-... 같은 주소라 링크 경로로 거르지 않는다.
    """
    base = "https://www.anthropic.com"
    soup = _soup(client, f"{base}/news")

    items, seen = [], set()
    for card in soup.select("article, li"):
        time_el = card.find("time")
        heading = card.find(["h1", "h2", "h3", "h4"])
        link = heading.find_parent("a", href=True) if heading else None
        if not time_el or not link:
            continue
        url = link["href"] if link["href"].startswith("http") else f"{base}{link['href']}"
        if url in seen:
            continue
        seen.add(url)
        published = _parse_date(time_el.get_text(), "%b %d, %Y")
        if published and published < _cutoff() - timedelta(days=1):  # 날짜만 있어 하루 여유
            continue
        body = max((p.get_text(" ", strip=True) for p in card.find_all("p")), key=len, default="")
        items.append(_item(src, heading.get_text(" ", strip=True), url, published, body))
    return items


def fetch_meta_ai(client: httpx.Client, src: dict) -> list[Item]:
    soup = _soup(client, "https://ai.meta.com/blog/")

    items, seen = [], set()
    for a in soup.select("a[href*='ai.meta.com/blog/']"):
        href = a["href"].split("?")[0]
        title = a.get_text(" ", strip=True)
        if href.rstrip("/").endswith("/blog") or href in seen or len(title) < 15:
            continue  # FEATURED, Learn More 같은 라벨 링크 제외
        seen.add(href)
        items.append(_item(src, title, href))
    return items


# ---------- 백필 (지난 날짜 수집) ----------
#
# 과거 데이터를 얻을 수 있는 소스만 쓴다. 트렌딩처럼 '지금' 목록만 주는 소스는 건너뛴다.
# 결과는 published 가 그 날짜(KST)인 항목으로 한정된다.

BACKFILL_SKIP = {"github_trending", "trendshift", "hf_models", "meta_ai"}


def _kst_day_range(day: str) -> tuple[int, int]:
    start = datetime.fromisoformat(day).replace(tzinfo=config.KST)
    return int(start.timestamp()), int((start + timedelta(days=1)).timestamp())


def backfill_rss(client: httpx.Client, src: dict, day: str) -> list[Item]:
    """RSS. backfill_pages 가 있으면 WordPress 식 ?paged=N 으로 더 과거까지 읽는다."""
    items = []
    for page in range(1, src.get("backfill_pages", 1) + 1):
        url = src["url"] if page == 1 else f"{src['url']}?paged={page}"
        try:
            got = fetch_rss(client, {**src, "url": url})
        except httpx.HTTPStatusError:
            break
        items += got
        oldest = min((it.published for it in got if it.published), default=None)
        if oldest and oldest[:10] < day:
            break
    return items


def backfill_hn(client: httpx.Client, src: dict, day: str) -> list[Item]:
    start, end = _kst_day_range(day)
    resp = client.get(
        "https://hn.algolia.com/api/v1/search",
        params={
            "tags": "story",
            "numericFilters": f"created_at_i>={start},created_at_i<{end},points>={src.get('min_points', 0)}",
            "hitsPerPage": 100,
        },
    )
    resp.raise_for_status()
    items = []
    for hit in sorted(resp.json()["hits"], key=lambda h: h.get("points") or 0, reverse=True):
        hn_url = f"https://news.ycombinator.com/item?id={hit['objectID']}"
        excerpt = f"HN {hit.get('points', 0)}점, 댓글 {hit.get('num_comments', 0)}개. 토론: {hn_url}"
        published = datetime.fromtimestamp(hit["created_at_i"], tz=timezone.utc)
        items.append(_item(src, hit.get("title", ""), hit.get("url") or hn_url, published, excerpt))
    return items


def backfill_hf_papers(client: httpx.Client, src: dict, day: str) -> list[Item]:
    resp = client.get("https://huggingface.co/api/daily_papers", params={"date": day, "limit": 50})
    resp.raise_for_status()
    papers = sorted(resp.json(), key=lambda p: p["paper"].get("upvotes", 0), reverse=True)
    published = datetime.fromisoformat(day).replace(hour=12, tzinfo=config.KST)  # 그날 큐레이션 기준
    return [
        _item(src, p["paper"]["title"], f"https://huggingface.co/papers/{p['paper']['id']}", published,
              f"upvotes {p['paper'].get('upvotes', 0)}. {p['paper'].get('summary', '')}")
        for p in papers
    ]


def backfill_geeknews(client: httpx.Client, src: dict, day: str) -> list[Item]:
    """GeekNews '지난 글' 페이지 (/past?day=)"""
    soup = _soup(client, f"https://news.hada.io/past?day={day}")
    published = datetime.fromisoformat(day).replace(hour=12, tzinfo=config.KST)
    items = []
    for row in soup.select("[data-topic-state-id]"):
        title = row.select_one(".topic-title-heading")
        desc = row.select_one(".topicdesc a")
        if title:
            url = f"https://news.hada.io/topic?id={row['data-topic-state-id']}"
            items.append(_item(src, title.get_text(), url, published, desc.get_text() if desc else ""))
    return items


BACKFILL_HANDLERS = {
    "rss": backfill_rss,
    "hn": backfill_hn,
    "hf_papers": backfill_hf_papers,
    # 목록 페이지에 날짜가 있어 그대로 쓰고, 날짜 필터는 fetch_all 에서 건다
    "anthropic": lambda client, src, day: fetch_anthropic(client, src),
    "github_releases": lambda client, src, day: fetch_github_releases(client, src),
}


def _kst_date(item: Item) -> str | None:
    if not item.published:
        return None
    return datetime.fromisoformat(item.published).astimezone(config.KST).strftime("%Y-%m-%d")


HANDLERS = {
    "rss": fetch_rss,
    "hn": fetch_hn,
    "hf_papers": fetch_hf_papers,
    "hf_models": fetch_hf_models,
    "github_trending": fetch_github_trending,
    "github_releases": fetch_github_releases,
    "trendshift": fetch_trendshift,
    "anthropic": fetch_anthropic,
    "meta_ai": fetch_meta_ai,
}


def fetch_all(backfill_day: str | None = None) -> list[Item]:
    """backfill_day 를 주면 그 날짜(KST)에 발행된 항목만 과거 데이터 경로로 수집한다."""
    items: list[Item] = []
    saved_age = config.MAX_AGE_HOURS
    if backfill_day:
        config.MAX_AGE_HOURS = 24 * 60  # RSS 시간 필터를 풀고 날짜로 거른다
    with httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=20, follow_redirects=True) as client:
        for src in load_sources():
            kind = src.get("type", "rss")
            if backfill_day and kind in BACKFILL_SKIP:
                print(f"  [skip] {src['name']}: 과거 데이터 없음 (트렌딩·날짜 없는 소스)")
                continue
            try:
                if backfill_day:
                    if src.get("backfill") == "geeknews_past":
                        got = backfill_geeknews(client, src, backfill_day)
                    else:
                        got = BACKFILL_HANDLERS[kind](client, src, backfill_day)
                    got = [it for it in got if _kst_date(it) == backfill_day]
                else:
                    got = HANDLERS[kind](client, src)
                kw = _keyword_regex(src.get("keywords", []))
                if kw:
                    got = [it for it in got if kw.search(f"{it.title} {it.excerpt}")]
                got = got[: src.get("limit", 10)]
                print(f"  [ok]   {src['name']}: {len(got)}")
                items.extend(got)
            except Exception as e:  # 한 소스 실패가 전체를 멈추지 않게
                print(f"  [fail] {src['name']}: {str(e)[:120]}")
    config.MAX_AGE_HOURS = saved_age
    return items
