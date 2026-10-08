import json
from dataclasses import dataclass

from .llm import run_with_fallback
from .models import DigestEntry, Item

MAX_ENTRIES = 12
# 무료 티어의 분당 토큰 한도를 고려해 입력 크기를 제한한다
MAX_INPUT_ITEMS = 70
MAX_EXCERPT_CHARS = 220

SYSTEM_PROMPT = f"""너는 AI 기술 뉴스 큐레이터다.
입력으로 오늘 수집된 AI 관련 기사 목록(JSON)이 주어진다.

할 일:
1. 실무 개발자에게 의미 있는 항목만 최대 {MAX_ENTRIES}개 고른다. 중복·홍보성·사소한 항목은 버린다.
   같은 소식이 여러 출처에 있으면 하나로 합치고 공식 출처의 URL 을 쓴다.
   category(news, research, repo, model, community)가 한쪽에 몰리지 않게 고루 섞는다.
2. 각 항목을 한국어 2~3문장으로 요약한다. 무엇이 새롭고 왜 중요한지 중심으로.
   입력에 없는 사실은 쓰지 않는다. 정보가 제목뿐이면 짧게 쓴다.
3. 각 항목에 소문자 영문 태그 1~3개를 붙인다 (예: llm, agent, open-source, research, tooling).
4. 오늘 전체를 관통하는 헤드라인(30자 내외)과 한 줄 요약을 쓴다.

반드시 아래 JSON 형식으로만 답한다. 다른 텍스트는 쓰지 않는다:
{{"headline": str, "summary": str,
 "entries": [{{"title": str, "url": str, "source": str, "summary": str, "tags": [str]}}]}}
url 과 source 는 입력값을 그대로 쓴다."""


def _round_robin(items: list[Item], limit: int) -> list[Item]:
    """소스별로 번갈아 뽑아, 입력 한도 때문에 뒤쪽 소스가 통째로 잘리지 않게 한다."""
    by_source: dict[str, list[Item]] = {}
    for it in items:
        by_source.setdefault(it.source, []).append(it)
    queues = list(by_source.values())
    picked: list[Item] = []
    while len(picked) < limit and any(queues):
        for q in queues:
            if q and len(picked) < limit:
                picked.append(q.pop(0))
    return picked


def _build_input(items: list[Item]) -> str:
    compact = [
        {
            "source": it.source,
            "category": it.category,
            "title": it.title,
            "url": it.url,
            "excerpt": it.excerpt[:MAX_EXCERPT_CHARS],
        }
        for it in _round_robin(items, MAX_INPUT_ITEMS)
    ]
    return json.dumps(compact, ensure_ascii=False)


def _parse_entries(data: dict, known_urls: set[str]) -> list[DigestEntry]:
    """입력에 없는 URL(환각)을 가진 항목은 버린다."""
    entries = []
    for e in data.get("entries", []):
        if not isinstance(e, dict) or e.get("url") not in known_urls:
            continue
        if not e.get("title") or not e.get("summary"):
            continue
        tags = [str(t).lower().strip() for t in e.get("tags", []) if str(t).strip()]
        entries.append(
            DigestEntry(
                title=str(e["title"]).strip(),
                url=e["url"],
                source=str(e.get("source", "")).strip(),
                summary=str(e["summary"]).strip(),
                tags=tags[:3],
            )
        )
    return entries[:MAX_ENTRIES]


@dataclass
class SummaryResult:
    headline: str
    summary: str
    entries: list[DigestEntry]
    generator: str  # provider/model


def summarize(day: str, items: list[Item]) -> SummaryResult:
    known_urls = {it.url for it in items}

    def validate(data: dict) -> None:
        if not data.get("headline") or not data.get("summary"):
            raise ValueError("headline/summary 누락")
        if not _parse_entries(data, known_urls):
            raise ValueError("유효한 항목이 없음 (URL 불일치 또는 형식 오류)")

    data, generator = run_with_fallback(day, SYSTEM_PROMPT, _build_input(items), validate)

    return SummaryResult(
        headline=str(data["headline"]).strip(),
        summary=str(data["summary"]).strip(),
        entries=_parse_entries(data, known_urls),
        generator=generator,
    )


DETAIL_PROMPT = """너는 AI 기술 뉴스 에디터다.
입력으로 기사 한 건의 제목, 요약, 원문 본문이 주어진다.
원문 본문에 있는 사실만으로 한국어 상세 정리를 Markdown 으로 쓴다.

형식 (제목 줄은 그대로 쓴다):
## 핵심 내용
- 원문의 주요 사실 3~6개. 수치·이름·날짜는 원문 그대로
## 배경
2~3문장. 원문에 배경 설명이 없으면 이 섹션을 빼라
## 왜 중요한가
실무 개발자 관점에서 2~3문장

규칙:
- 원문에 없는 사실, 추측, 과장을 쓰지 않는다
- 원문이 영어여도 한국어로 쓴다. 제품명·고유명사는 원어 유지
- 600~1200자

반드시 {"detail": "<Markdown>"} JSON 으로만 답한다."""


def write_detail(day: str, entry: DigestEntry, article_text: str) -> tuple[str, str]:
    """원문 본문으로 상세 Markdown 을 쓴다. 반환: (detail, "provider/model")"""
    user = json.dumps(
        {"title": entry.title, "summary": entry.summary, "article": article_text},
        ensure_ascii=False,
    )

    def validate(data: dict) -> None:
        detail = str(data.get("detail", ""))
        if len(detail) < 200 or "## 핵심 내용" not in detail:
            raise ValueError("상세 형식 불일치")

    data, generator = run_with_fallback(day, DETAIL_PROMPT, user, validate)
    return str(data["detail"]).strip(), generator
