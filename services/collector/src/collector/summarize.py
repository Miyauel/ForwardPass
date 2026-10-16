import json
from dataclasses import dataclass

from .llm import run_with_fallback
from .models import DigestEntry, Item

MAX_ENTRIES = 30  # 점수 부풀리기 방지선. 실제 개수는 중요도가 정하고, 넘으면 경고를 남긴다
MIN_IMPORTANCE = 3  # 새 브리핑: 이 점수 이상은 모두 발행 ('알아두면 좋은 것'까지 담는다)
SUPPLEMENT_IMPORTANCE = 4  # 이미 다른 주체가 쓴 브리핑에 보탤 때는 이 점수 이상만
MAX_CANDIDATES = 45  # 응답 파싱 안전 한도
SCORING_TIMEOUT = 300  # 3점 이상을 모두 돌려받아 응답이 길다
SCORING_RETRIES = 2  # 채점은 하루 한 번이라 서버 과부하(503) 같은 일시적 실패는 기다렸다 같은 모델로 다시 한다
SCORING_RETRY_WAIT = 60
# 무료 티어의 분당 토큰 한도를 고려해 입력 크기를 제한한다
MAX_INPUT_ITEMS = 100
MAX_EXCERPT_CHARS = 220

IMPORTANCE_RUBRIC = """중요도 기준 (AI 를 활용·개발하는 실무 개발자 관점, 1~5점):
5 = 업계 흐름을 바꾸는 발표. 주요 프런티어 모델 출시, 큰 가격 변화, 주요 플랫폼의 대형 기능. 대부분의 날은 0~2개
4 = 개발자가 알아두거나 바로 써볼 만한 것.
    주요 도구·라이브러리·SDK 출시, 쓸 만한 오픈 모델, 바로 써볼 수 있는 새 도구·MCP 서버·기법,
    개발자 사이에서 화제가 된 실험·사례(HN 상위 등), 주목받는 논문(HF Papers 상위 등), 국내 주요 AI 소식
    AI 보안 이슈(프롬프트 인젝션, 에이전트·MCP 취약점, AI 를 악용한 공격, 모델·데이터 유출)
3 = 알아두면 좋은 정도. 소규모 업데이트, 의견·후기 글, 일반적인 연구, 흥미로운 개인 프로젝트
2 = 특정 관심층에만 의미. 좁은 주제의 논문, 투자·인사 소식, 행사
1 = 홍보성·가십·AI 와 거의 무관
AI 보안 이슈(프롬프트 인젝션, 에이전트·MCP 취약점, AI 악용 공격, AI 도입 보안 거버넌스)는 4점 이상이다.
코딩 에이전트·LLM 을 실무에 쓰는 구체적인 기법·가이드·패턴 정리는 4점이다.
점수는 정직하게 매긴다. 개수를 채우려고 점수를 올리지 않는다."""


def _system_prompt() -> str:
    return f"""너는 AI 기술 뉴스 큐레이터다.
입력 JSON 의 items 는 오늘 수집된 AI 관련 기사 목록이고,
already_covered 는 오늘과 최근 며칠 동안 이미 발행한 소식의 제목이다.

{IMPORTANCE_RUBRIC}

할 일:
1. items 를 위 기준으로 채점하고, 3점 이상인 후보를 빠짐없이 모두 점수가 높은 순으로 돌려준다.
   같은 점수 안에서는 더 중요한 것을 앞에 둔다.
   같은 소식이 여러 출처에 있으면 하나로 합치고 공식 출처의 URL 을 쓴다.
   already_covered 와 같은 소식은 URL·매체가 달라도 넣지 않는다 (새 사실이 있는 후속 소식만 예외).
2. 각 후보에 importance(정수 1~5)와 reason(한국어 한 문장, 왜 그 점수인지)을 붙인다.
3. title 은 한국어로 새로 쓴다 (제품명·고유명사는 원어 유지, 40자 내외).
4. summary 는 한국어 2~3문장. 무엇이 새롭고 왜 중요한지 중심으로. 입력에 없는 사실·추측은 쓰지 않는다.
5. 각 후보에 소문자 영문 태그 1~3개를 붙인다 (예: llm, agent, open-source, research, tooling).
6. 점수가 높은 후보를 바탕으로 오늘을 관통하는 headline(30자 내외)과 한 줄 summary 를 한국어로 쓴다.

반드시 아래 JSON 형식으로만 답한다. 다른 텍스트는 쓰지 않는다:
{{"headline": str, "summary": str,
 "entries": [{{"title": str, "url": str, "source": str, "summary": str, "tags": [str],
               "importance": int, "reason": str}}]}}
url 과 source 는 입력값을 그대로 쓴다. 3점 이상인 새 소식이 없으면 entries 는 빈 배열이다."""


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


@dataclass
class Scored:
    entry: DigestEntry
    importance: int
    reason: str


def _importance(value) -> int:
    try:
        return max(1, min(5, int(value)))
    except (TypeError, ValueError):
        return 0


def _parse_scored(data: dict, known_urls: set[str]) -> list[Scored]:
    """입력에 없는 URL(환각)·형식 오류는 버리고, 점수 높은 순으로 정렬한다."""
    scored = []
    for e in data.get("entries", []):
        if not isinstance(e, dict) or e.get("url") not in known_urls:
            continue
        if not e.get("title") or not e.get("summary"):
            continue
        tags = [str(t).lower().strip() for t in e.get("tags", []) if str(t).strip()]
        entry = DigestEntry(
            title=str(e["title"]).strip(),
            url=e["url"],
            source=str(e.get("source", "")).strip(),
            summary=str(e["summary"]).strip(),
            tags=tags[:3],
        )
        scored.append(Scored(entry, _importance(e.get("importance")), str(e.get("reason", "")).strip()))
    return sorted(scored, key=lambda s: -s.importance)[:MAX_CANDIDATES]


def select(scored: list[Scored], max_entries: int, min_importance: int) -> tuple[list[Scored], list[Scored]]:
    """
    min_importance 이상을 점수 순으로 max_entries 까지 발행한다.
    반환: (발행할 것, 기준은 넘었지만 상한 때문에 빠진 것)
    """
    qualified = [s for s in scored if s.importance >= min_importance]
    return qualified[:max_entries], qualified[max_entries:]


@dataclass
class SummaryResult:
    headline: str
    summary: str
    entries: list[DigestEntry]  # 발행할 항목 (중요도 순)
    candidates: list[Scored]  # 채점된 전체 후보 (선정 기록용)
    selected_urls: set[str]
    capped_urls: set[str]  # 4점 이상인데 상한 때문에 빠진 것
    generator: str  # provider/model


def summarize(
    day: str,
    items: list[Item],
    covered: list[str] | None = None,
    max_entries: int = MAX_ENTRIES,
    min_importance: int = MIN_IMPORTANCE,
) -> SummaryResult:
    """
    후보를 채점받아 min_importance 이상은 모두 발행한다. 개수는 그날 소식에 따라 달라진다.
    covered: 이미 발행한 소식 제목 (같은 소식을 다른 URL 로 다시 고르지 않게)
    """
    known_urls = {it.url for it in items}
    # 입력 8건당 1개, 최대 10개 (86건이면 10개). 정말 조용한 날은 입력 자체가 적어 기준도 낮아진다
    min_candidates = min(10, max(1, min(len(items), MAX_INPUT_ITEMS) // 8))

    def validate(data: dict) -> None:
        if not data.get("headline") or not data.get("summary"):
            raise ValueError("headline/summary 누락")
        scored = _parse_scored(data, known_urls)
        # 3점 항목 없이 적게 돌려준 응답은 '3점 이상 모두' 지시를 무시하고 4점 이상만 고른 것으로 보고 넘긴다.
        # 3점이 섞여 있으면 기준대로 채점한 것이라 개수가 적어도 받는다 (엄격한 모델이 7~9개만 고르는 날이 있다)
        if len(scored) < min_candidates and not any(s.importance == 3 for s in scored):
            dist = ", ".join(f"{n}점 {sum(s.importance == n for s in scored)}" for n in (5, 4, 3))
            raise ValueError(f"후보가 적고 3점 항목이 없음 ({len(scored)}개 < {min_candidates}개; {dist})")
        if data.get("entries") and not scored:
            raise ValueError("유효한 항목이 없음 (URL 불일치 또는 형식 오류)")
        if scored and not any(s.importance for s in scored):
            raise ValueError("중요도 점수 누락")
        if scored and sum(_has_hangul(s.entry.title) for s in scored) < len(scored) / 2:
            raise ValueError("제목이 한국어가 아님")

    data, generator = run_with_fallback(
        day, _system_prompt(), _build_input(items, covered or []), validate,
        scoring=True, timeout=SCORING_TIMEOUT, retries=SCORING_RETRIES, retry_wait=SCORING_RETRY_WAIT,
    )
    candidates = [s for s in _parse_scored(data, known_urls) if _has_hangul(s.entry.title)]
    picked, capped = select(candidates, max_entries, min_importance)

    return SummaryResult(
        headline=str(data["headline"]).strip(),
        summary=str(data["summary"]).strip(),
        entries=[s.entry for s in picked],
        candidates=candidates,
        selected_urls={s.entry.url for s in picked},
        capped_urls={s.entry.url for s in capped},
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


def write_detail(day: str, entry: DigestEntry, article_text: str, offset: int = 0) -> tuple[str, str]:
    """
    원문 본문으로 상세 Markdown 을 쓴다. 반환: (detail, "provider/model")
    offset: 항목 순번. 항목마다 시작 제공자를 바꿔 한 제공자의 분당 한도에 몰리지 않게 한다.
    """
    user = json.dumps(
        {"title": entry.title, "summary": entry.summary, "article": article_text},
        ensure_ascii=False,
    )

    def validate(data: dict) -> None:
        detail = str(data.get("detail", ""))
        if len(detail) < 200 or "## 핵심 내용" not in detail:
            raise ValueError("상세 형식 불일치")

    data, generator = run_with_fallback(day, DETAIL_PROMPT, user, validate, offset=offset)
    detail = str(data["detail"]).strip()
    # 모델이 앞에 기사 제목 등을 덧붙이면 '## 핵심 내용' 앞부분을 잘라낸다
    detail = detail[detail.index("## 핵심 내용"):]
    return detail, generator
