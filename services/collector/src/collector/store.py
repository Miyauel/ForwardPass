"""
content/ 읽기·쓰기. Git 저장소가 곧 DB 이고, 중복 판단도 여기 기록을 기준으로 한다.

  content/raw/YYYY-MM-DD.json   수집 원본
  content/news/YYYY-MM-DD.md    다이제스트 (여러 작성 주체가 merge 로 항목을 보탬)
  content/items/YYYY-MM-DD/<id>.md  항목 상세 (선택. 있으면 다이제스트에 '자세히 보기' 링크)
"""

import json
import re
from dataclasses import dataclass
from datetime import date, timedelta
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import yaml

from . import config
from .models import Digest, DigestEntry, Item

_HEADING_RE = re.compile(r"^## (.+)$", re.M)
_SOURCE_LINK_RE = re.compile(r"^- 출처: \[([^\]]*)\]\((\S+?)\)\s*$", re.M)
_TAGS_RE = re.compile(r"^- 태그: (.*)$", re.M)
_BY_RE = re.compile(r"^- 작성: (.*)$", re.M)
_IMAGE_RE = re.compile(r"^!\[[^\]]*\]\((\S+?)\)\s*$", re.M)
_FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
REQUIRED_FIELDS = {"title": str, "date": str, "summary": str, "tags": list, "generator": str, "itemCount": int}


@dataclass
class PublishedEntry:
    date: str
    title: str
    url: str
    by: str


def raw_path(day: str):
    return config.RAW_DIR / f"{day}.json"


def news_path(day: str):
    return config.NEWS_DIR / f"{day}.md"


def item_path(day: str, item_id: str):
    return config.ITEMS_DIR / day / f"{item_id}.md"


def item_url(day: str, item_id: str) -> str:
    return f"/posts/{day}/{item_id}/"


def _previous_days(day: str, days: int) -> list[str]:
    base = date.fromisoformat(day)
    return [(base - timedelta(days=i)).isoformat() for i in range(1, days + 1)]


def normalize_url(url: str) -> str:
    """중복 비교용: 추적 파라미터·프래그먼트·끝 슬래시를 무시한다."""
    parts = urlsplit(url.strip())
    query = urlencode([(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_") and k != "ref"])
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), query, ""))


# ---------- raw ----------

def save_raw(day: str, items: list[Item]) -> None:
    config.RAW_DIR.mkdir(parents=True, exist_ok=True)
    data = {"date": day, "items": [it.to_dict() for it in items]}
    raw_path(day).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_raw(day: str) -> list[Item]:
    data = json.loads(raw_path(day).read_text("utf-8"))
    return [Item(**it) for it in data["items"]]


# ---------- digest ----------

def parse_digest(text: str) -> tuple[dict, list[DigestEntry]]:
    """다이제스트 Markdown → (frontmatter, 항목들). 출처 링크가 없는 항목은 url="" 로 둔다."""
    text = text.replace("\r\n", "\n")
    m = _FRONT_RE.match(text)
    front = (yaml.safe_load(m.group(1)) if m else None) or {}
    if isinstance(front.get("date"), date):  # 따옴표 없이 쓴 날짜도 허용
        front["date"] = front["date"].isoformat()
    body = text[m.end():] if m else text

    entries = []
    for sec in re.split(r"^(?=## )", body, flags=re.M):
        h = _HEADING_RE.match(sec)
        if not h:
            continue
        rest = sec[h.end():]
        link = _SOURCE_LINK_RE.search(rest)
        tags = _TAGS_RE.search(rest)
        by = _BY_RE.search(rest)
        summary = rest[: link.start()] if link else rest
        image = _IMAGE_RE.search(summary)
        if image:
            summary = summary[: image.start()] + summary[image.end():]
        entries.append(
            DigestEntry(
                title=h.group(1).strip(),
                url=link.group(2) if link else "",
                source=link.group(1) if link else "",
                summary=summary.strip(),
                tags=[t.strip() for t in tags.group(1).split(",") if t.strip()] if tags else [],
                by=by.group(1).strip() if by else "",
                image=image.group(1) if image else "",
            )
        )
    return front, entries


def load_digest(day: str) -> Digest | None:
    p = news_path(day)
    if not p.exists():
        return None
    front, entries = parse_digest(p.read_text("utf-8"))
    # 예전 형식(항목별 작성자 없음)은 frontmatter 의 generator 를 물려받는다
    for e in entries:
        e.by = e.by or str(front.get("generator", ""))
    return Digest(date=day, headline=front.get("title", ""), summary=front.get("summary", ""), entries=entries)


def save_digest(digest: Digest) -> None:
    """AGENTS.md 의 '콘텐츠 계약' 형식으로 Markdown 저장"""
    front = {
        "title": digest.headline,
        "date": digest.date,
        "summary": digest.summary,
        "tags": digest.tags,
        "generator": digest.generator,
        "itemCount": len(digest.entries),
    }
    if digest.image:
        front["image"] = digest.image
    lines = ["---", yaml.safe_dump(front, allow_unicode=True, sort_keys=False).strip(), "---", ""]
    for e in digest.entries:
        lines += [f"## {e.title}", ""]
        if e.image:
            lines += [f"![]({e.image})", ""]
        lines += [e.summary, "", f"- 출처: [{e.source}]({e.url})"]
        if e.tags:
            lines.append(f"- 태그: {', '.join(e.tags)}")
        if e.by:
            lines.append(f"- 작성: {e.by}")
        if item_path(digest.date, e.id).exists():
            lines.append(f"- [자세히 보기 →]({item_url(digest.date, e.id)})")
        lines.append("")

    config.NEWS_DIR.mkdir(parents=True, exist_ok=True)
    news_path(digest.date).write_text("\n".join(lines), encoding="utf-8")


def save_item(day: str, entry: DigestEntry, detail: str, detail_by: str) -> None:
    """항목 상세 파일 저장. 다이제스트의 요약·출처를 frontmatter 로 함께 둔다."""
    front = {
        "title": entry.title,
        "date": day,
        "url": entry.url,
        "source": entry.source,
        "summary": entry.summary,
        "tags": entry.tags,
        "by": entry.by,
        "detailBy": detail_by,
    }
    if entry.image:
        front["image"] = entry.image
    p = item_path(day, entry.id)
    p.parent.mkdir(parents=True, exist_ok=True)
    body = yaml.safe_dump(front, allow_unicode=True, sort_keys=False).strip()
    p.write_text(f"---\n{body}\n---\n\n{detail.strip()}\n", encoding="utf-8")


def set_item_image(day: str, entry: DigestEntry) -> None:
    """상세 파일이 있으면 frontmatter 의 대표 이미지를 갱신한다."""
    p = item_path(day, entry.id)
    if not p.exists() or not entry.image:
        return
    text = p.read_text("utf-8").replace("\r\n", "\n")
    m = _FRONT_RE.match(text)
    front = (yaml.safe_load(m.group(1)) if m else None) or {}
    front["image"] = entry.image
    body = yaml.safe_dump(front, allow_unicode=True, sort_keys=False).strip()
    rest = text[m.end():] if m else text
    p.write_text(f"---\n{body}\n---\n{rest}", encoding="utf-8")


def attach_detail(day: str, url: str, detail: str, detail_by: str) -> bool:
    """오늘 다이제스트의 기존 항목에 상세를 붙인다. 이미 상세가 있으면 False."""
    digest = load_digest(day)
    key = normalize_url(url)
    entry = next((e for e in digest.entries if normalize_url(e.url) == key), None) if digest else None
    if entry is None or item_path(day, entry.id).exists() or not detail.strip():
        return False
    save_item(day, entry, detail, detail_by)
    save_digest(digest)  # '자세히 보기' 링크 추가
    return True


def selection_path(day: str):
    return config.CONTENT_DIR / "state" / "selection" / f"{day}.json"


def selection_is_partial(day: str) -> bool:
    path = selection_path(day)
    runs = json.loads(path.read_text("utf-8")) if path.exists() else []
    return bool(runs and runs[-1].get("partial"))


def save_selection(day: str, result, by: str) -> None:
    """
    채점 결과를 남긴다 (뽑힌 것·빠진 것 모두, 점수와 이유 포함). 기준을 조정할 때 근거로 쓴다.
    같은 날 여러 번 돌면 실행 기록이 뒤에 쌓인다. content/state 는 사이트 빌드에 쓰이지 않는다.
    """
    from datetime import datetime

    p = selection_path(day)
    runs = json.loads(p.read_text("utf-8")) if p.exists() else []
    runs.append({
        "by": by,
        "partial": result.partial,
        "scored_count": result.scored_count,
        "input_count": result.input_count,
        "at": datetime.now(config.KST).isoformat(timespec="seconds"),
        "candidates": [
            {
                "importance": c.importance,
                "by": c.entry.by,
                # selected = 발행, capped = 4점 이상인데 상한으로 제외, below = 기준 미달
                "status": (
                    "selected" if c.entry.url in result.selected_urls
                    else "capped" if c.entry.url in result.capped_urls
                    else "below"
                ),
                "title": c.entry.title,
                "url": c.entry.url,
                "source": c.entry.source,
                "reason": c.reason,
            }
            for c in result.candidates
        ],
    })
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(runs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ---------- 중복 판단 ----------

def published_entries(
    day: str, days: int = config.DEDUPE_DAYS, include_today: bool = False, include_future: bool = False
) -> list[PublishedEntry]:
    """최근 발행된 다이제스트 항목 (모든 작성 주체 포함). include_future 는 백필용 (day 이후 전부)"""
    out = []
    future = sorted(f.stem for f in config.NEWS_DIR.glob("*.md") if f.stem > day) if include_future else []
    for d in future + ([day] if include_today else []) + _previous_days(day, days):
        digest = load_digest(d)
        if digest:
            out += [PublishedEntry(d, e.title, e.url, e.by) for e in digest.entries if e.url]
    return out


def recent_urls(day: str) -> set[str]:
    """수집 단계 제외 대상: 최근 수집(raw)된 URL + 최근 발행(news)된 URL"""
    urls: set[str] = set()
    for d in _previous_days(day, config.DEDUPE_DAYS):
        p = raw_path(d)
        if p.exists():
            urls.update(it["url"] for it in json.loads(p.read_text("utf-8"))["items"])
    urls.update(e.url for e in published_entries(day))
    return urls


@dataclass
class MergeResult:
    digest: Digest
    added: list[DigestEntry]
    skipped: list[tuple[str, str]]  # (제목, 이유)
    detailed: list[str]  # 상세가 새로 붙은 항목 제목


def merge_entries(
    day: str,
    new_entries: list[DigestEntry],
    by: str,
    headline: str | None = None,
    summary: str | None = None,
) -> MergeResult:
    """
    오늘 다이제스트에 항목을 보탠다. 없으면 새로 만든다.
    - 오늘 이미 있는 URL, 최근 DEDUPE_DAYS 일 발행된 URL 은 건너뛴다
    - 하루 최대 MAX_DAILY_ENTRIES 개
    - headline/summary 를 주면 교체한다 (마지막 작성 주체가 하루 전체를 보고 다시 쓰는 용도)
    - detail 이 있으면 상세 파일을 만든다. 오늘 이미 있는 항목이라도 상세가 없으면 상세만 붙인다
    - importance 5 항목(업계 흐름을 바꾸는 발표)은 맨 위에, 나머지는 맨 아래에 붙는다.
      늦게 보탠 큰 소식이 목록 끝에 묻히지 않게 하려는 것이다
    """
    digest = load_digest(day)
    if digest is None:
        if not headline or not summary:
            raise ValueError("오늘 다이제스트가 없어 headline 과 summary 가 필요합니다.")
        digest = Digest(date=day, headline=headline, summary=summary, entries=[])

    today = {normalize_url(e.url): e for e in digest.entries}
    taken = {k: f"오늘 이미 있음 ({e.by})" for k, e in today.items()}
    for e in published_entries(day):
        taken.setdefault(normalize_url(e.url), f"{e.date} 에 발행됨 ({e.by})")

    added, skipped, details = [], [], []  # details: (entry, detail)
    top = 0  # 이번 merge 에서 맨 위에 넣은 5점 항목 수 (넣은 순서 유지)
    for e in new_entries:
        key = normalize_url(e.url)
        if not e.url or not e.title or not e.summary:
            skipped.append((e.title or e.url, "title/url/summary 누락"))
        elif key in today and e.detail and not item_path(day, today[key].id).exists():
            details.append((today[key], e.detail))  # 다른 주체가 쓴 항목에 상세만 보탬
        elif key in taken:
            skipped.append((e.title, taken[key]))
        elif len(digest.entries) >= config.MAX_DAILY_ENTRIES:
            skipped.append((e.title, f"하루 최대 {config.MAX_DAILY_ENTRIES}개 초과"))
        else:
            e.by = e.by or by
            e.tags = [t.lower().strip() for t in e.tags if t.strip()][:3]
            if e.importance >= 5:
                digest.entries.insert(top, e)
                top += 1
            else:
                digest.entries.append(e)
            taken[key] = "이번 merge 에서 추가됨"
            added.append(e)
            if e.detail:
                details.append((e, e.detail))

    if headline:
        digest.headline = headline
    if summary:
        digest.summary = summary
    for entry, detail in details:
        save_item(day, entry, detail, by)
    if digest.entries:
        save_digest(digest)
    return MergeResult(digest, added, skipped, [entry.title for entry, _ in details])


def validate_digest(day: str) -> tuple[list[str], list[str]]:
    """콘텐츠 계약 + 중복 검사. 반환: (errors, warnings)"""
    p = news_path(day)
    if not p.exists():
        return [f"파일이 없습니다: {p.relative_to(config.ROOT)}"], []

    errors, warnings = [], []
    front, entries = parse_digest(p.read_text("utf-8"))

    for key, typ in REQUIRED_FIELDS.items():
        if not isinstance(front.get(key), typ):
            errors.append(f"frontmatter '{key}' 누락 또는 형식 오류 ({typ.__name__} 이어야 함)")
    if front.get("date") not in (None, day):
        errors.append(f"date 가 파일명과 다릅니다: {front.get('date')} != {day}")
    if not entries:
        errors.append("## 항목이 없습니다")
    if isinstance(front.get("itemCount"), int) and front["itemCount"] != len(entries):
        errors.append(f"itemCount({front['itemCount']}) 와 실제 항목 수({len(entries)}) 가 다릅니다")

    seen: dict[str, str] = {}
    for e in entries:
        key = normalize_url(e.url)
        if not e.url:
            errors.append(f"출처 링크 없음: {e.title}")
        elif key in seen:
            errors.append(f"같은 다이제스트 안에서 중복: {e.url} ({seen[key]} / {e.title})")
        else:
            seen[key] = e.title
        if not e.by:
            warnings.append(f"작성 주체(- 작성:) 없음: {e.title}")

    for pe in published_entries(day):
        key = normalize_url(pe.url)
        if key in seen:
            errors.append(f"{pe.date} 에 이미 발행된 URL: {pe.url} ({seen[key]})")

    ids = {DigestEntry(title="", url=e.url, source="", summary="").id for e in entries if e.url}
    item_dir = config.ITEMS_DIR / day
    if item_dir.exists():
        for f in item_dir.glob("*.md"):
            if f.stem not in ids:
                errors.append(f"다이제스트에 없는 상세 파일: {f.relative_to(config.ROOT)}")

    raw_urls = {normalize_url(it.url) for it in load_raw(day)} if raw_path(day).exists() else set()
    for key, title in seen.items():
        if raw_urls and key not in raw_urls:
            warnings.append(f"raw 에 없는 URL (직접 찾은 출처라면 무시): {title}")
    return errors, warnings
