"""
소스 수집기. sources.yaml 의 type 마다 핸들러 하나.

  rss              RSS/Atom 피드
  hn               Hacker News 프론트페이지 (Algolia API)
  hf_papers        Hugging Face Daily Papers (API)
  hf_models        Hugging Face 트렌딩 모델 (API)
  github_trending  GitHub Trending (HTML)
  trendshift       Trendshift (HTML)
  anthropic        Anthropic News (HTML)
  meta_ai          Meta AI Blog (HTML)

새 소스가 RSS 를 제공하면 rss 로 추가하고, 아니면 핸들러를 만들어 HANDLERS 에 등록한다.
"""

import html
import re
import time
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
    "OpenAI", "Anthropic", "agent", "agents", "agentic", "MCP", "RAG", "inference",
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


def _keyword_regex(keywords: list[str]) -> re.Pattern | None:
    if not keywords:
        return None
    if keywords == ["ai"]:
        keywords = AI_KEYWORDS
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
        parsed = entry.get("published_parsed") or entry.get("updated_parsed")
        published = datetime.fromtimestamp(time.mktime(parsed), tz=timezone.utc) if parsed else None
        if published and published < _cutoff():
            continue
        items.append(_item(src, entry.get("title", ""), entry.get("link", ""), published, entry.get("summary", "")))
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
        meta = ", ".join(x.get_text(" ", strip=True) for x in (lang, stars) if x)
        items.append(_item(src, repo, f"https://github.com/{repo}", None, f"{desc} ({meta})" if meta else desc))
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
    soup = _soup(client, "https://www.anthropic.com/news")

    items, seen = [], set()
    for a in soup.select("a[href^='/news/']"):
        href = a["href"]
        title_el = a.select_one("[class*='title']")
        if href in seen or not title_el:
            continue
        seen.add(href)
        time_el = a.find("time")
        published = _parse_date(time_el.get_text(), "%b %d, %Y") if time_el else None
        if published and published < _cutoff() - timedelta(days=1):  # 날짜만 있어 하루 여유
            continue
        body = a.select_one("p")
        items.append(_item(src, title_el.get_text(), f"https://www.anthropic.com{href}", published,
                           body.get_text() if body else ""))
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


HANDLERS = {
    "rss": fetch_rss,
    "hn": fetch_hn,
    "hf_papers": fetch_hf_papers,
    "hf_models": fetch_hf_models,
    "github_trending": fetch_github_trending,
    "trendshift": fetch_trendshift,
    "anthropic": fetch_anthropic,
    "meta_ai": fetch_meta_ai,
}


def fetch_all() -> list[Item]:
    items: list[Item] = []
    with httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=20, follow_redirects=True) as client:
        for src in load_sources():
            try:
                got = HANDLERS[src.get("type", "rss")](client, src)
                kw = _keyword_regex(src.get("keywords", []))
                if kw:
                    got = [it for it in got if kw.search(f"{it.title} {it.excerpt}")]
                got = got[: src.get("limit", 10)]
                print(f"  [ok]   {src['name']}: {len(got)}")
                items.extend(got)
            except Exception as e:  # 한 소스 실패가 전체를 멈추지 않게
                print(f"  [fail] {src['name']}: {str(e)[:120]}")
    return items
