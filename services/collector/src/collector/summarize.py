import json
from dataclasses import dataclass

from .llm import run_with_fallback
from .models import DigestEntry, Item

MAX_ENTRIES = 12
# 무료 티어의 분당 토큰 한도를 고려해 입력 크기를 제한한다
MAX_INPUT_ITEMS = 70
MAX_EXCERPT_CHARS = 220

def _system_prompt(max_entries: int) -> str:
    return f"""너는 AI 기술 뉴스 큐레이터다.
입력 JSON 의 items 는 오늘 수집된 AI 관련 기사 목록이고,
already_covered 는 오늘과 최근 며칠 동안 이미 발행한 소식의 제목이다.

할 일:
1. 실무 개발자에게 의미 있는 항목만 최대 {max_entries}개 고른다. 중복·홍보성·사소한 항목은 버린다.
   같은 소식이 여러 출처에 있으면 하나로 합치고 공식 출처의 URL 을 쓴다.
   already_covered 와 같은 소식은 URL·매체가 달라도 고르지 않는다 (새 사실이 있는 후속 소식만 예외).
   category(news, research, repo, model, community)가 한쪽에 몰리지 않게 고루 섞는다.
2. title 은 한국어로 새로 쓴다 (제품명·고유명사는 원어 유지, 40자 내외).
3. 각 항목을 한국어 2~3문장으로 요약한다. 무엇이 새롭고 왜 중요한지 중심으로.
   입력에 없는 사실·추측은 쓰지 않는다. 정보가 제목뿐이면 짧게 쓴다.
4. 각 항목에 소문자 영문 태그 1~3개를 붙인다 (예: llm, agent, open-source, research, tooling).
5. 오늘 전체를 관통하는 헤드라인(30자 내외)과 한 줄 요약을 한국어로 쓴다.

반드시 아래 JSON 형식으로만 답한다. 다른 텍스트는 쓰지 않는다:
{{"headline": str, "summary": str,
 "entries": [{{"title": str, "url": str, "source": str, "summary": str, "tags": [str]}}]}}
url 과 source 는 입력값을 그대로 쓴다. 고를 만한 새 소식이 없으면 entries 는 빈 배열이다."""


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


def _build_input(items: list[Item], covered: list[str]) -> str:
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
    return json.dumps({"already_covered": covered, "items": compact}, ensure_ascii=False)


def _has_hangul(text: str) -> bool:
    return any("가" <= ch <= "힣" for ch in text)


def _parse_entries(data: dict, known_urls: set[str], limit: int = MAX_ENTRIES) -> list[DigestEntry]:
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
    return entries[:limit]


@dataclass
class SummaryResult:
    headline: str
    summary: str
    entries: list[DigestEntry]
    generator: str  # provider/model


def summarize(day: str, items: list[Item], covered: list[str] | None = None, max_entries: int = MAX_ENTRIES) -> SummaryResult:
    """covered: 이미 발행한 소식 제목 (같은 소식을 다른 URL 로 다시 고르지 않게)"""
    known_urls = {it.url for it in items}

    def validate(data: dict) -> None:
        if not data.get("headline") or not data.get("summary"):
            raise ValueError("headline/summary 누락")
        entries = _parse_entries(data, known_urls, max_entries)
        if data.get("entries") and not entries:
            raise ValueError("유효한 항목이 없음 (URL 불일치 또는 형식 오류)")
        if entries and sum(_has_hangul(e.title) for e in entries) < len(entries) / 2:
            raise ValueError("제목이 한국어가 아님")

    data, generator = run_with_fallback(
        day, _system_prompt(max_entries), _build_input(items, covered or []), validate
    )
    entries = [e for e in _parse_entries(data, known_urls, max_entries) if _has_hangul(e.title)]

    return SummaryResult(
        headline=str(data["headline"]).strip(),
        summary=str(data["summary"]).strip(),
        entries=entries,
        generator=generator,
    )


DETAIL_PROMPT = """너는 AI 기술 뉴스 에디터다.
입력으로 기사 한 건의 제목, 요약, 원문 본문(Markdown, 표 포함)이 주어진다.
원문 본문에 있는 사실만으로 한국어 상세 정리를 Markdown 으로 쓴다.

형식 (제목 줄은 그대로 쓴다):
## 핵심 내용
- 원문의 주요 사실 3~6개. 수치·이름·날짜는 원문 그대로
## 주요 수치
원문에 벤치마크·가격·사양·성능 같은 수치 표나 비교가 있으면, 독자가 원문을 열지 않아도 되게
핵심 수치를 Markdown 표로 옮긴다. 숫자·단위·모델명은 원문과 한 글자도 다르지 않게 쓰고,
행·열 이름만 한국어로 다듬는다. 표가 여러 개면 각각 짧은 소제목(굵게)을 붙인다.
원문에 이런 수치가 없으면 이 섹션을 통째로 뺀다
## 배경
2~3문장. 원문에 배경 설명이 없으면 이 섹션을 빼라
## 왜 중요한가
실무 개발자 관점에서 2~3문장

규칙:
- 원문에 없는 사실, 추측, 과장을 쓰지 않는다. '배경'과 '왜 중요한가'도 원문 내용에 근거한다
- 원문이 영어여도 한국어로 쓴다. 제품명·고유명사·벤치마크 이름은 원어 유지
- 첫 줄은 반드시 '## 핵심 내용' 이다 (기사 제목을 다시 쓰지 않는다)
- 표를 제외한 본문은 600~1200자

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
    detail = str(data["detail"]).strip()
    # 모델이 앞에 기사 제목 등을 덧붙이면 '## 핵심 내용' 앞부분을 잘라낸다
    detail = detail[detail.index("## 핵심 내용"):]
    return detail, generator
