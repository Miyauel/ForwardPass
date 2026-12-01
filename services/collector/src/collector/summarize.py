import json
import time
from dataclasses import dataclass

from .llm import LLMError, run_with_fallback
from .models import DigestEntry, Item

MAX_ENTRIES = 30  # 점수 부풀리기 방지선. 실제 개수는 중요도가 정하고, 넘으면 경고를 남긴다
MIN_IMPORTANCE = 3  # 새 브리핑: 이 점수 이상은 모두 발행 ('알아두면 좋은 것'까지 담는다)
SUPPLEMENT_IMPORTANCE = 4  # 이미 다른 주체가 쓴 브리핑에 보탤 때는 이 점수 이상만
SCORING_BATCH_SIZE = 20
SCORING_TIMEOUT = 60
SCORING_RETRIES = 1
SCORING_RETRY_WAIT = 20
# 한 회차에서 503(수요 폭주)·429 로 모든 모델이 빠지면 남은 묶음은 건너뛰고,
# 채점 못 한 기사만 모아 잠시 쉰 뒤 다시 채점한다. 이런 실패는 보통 몇 분 안에 풀린다
SCORING_ROUND_WAITS = (60, 120, 180)
SCORING_BUDGET_SECONDS = 12 * 60  # 이 시간을 넘기면 재시도 회차를 더 시작하지 않는다
MAX_INPUT_ITEMS = 120
MAX_EXCERPT_CHARS = 220

IMPORTANCE_RUBRIC = """중요도 기준 (AI 소식을 챙겨 보는 일반 독자 관점, 1~5점):
5 = 업계 흐름을 바꾸는 발표. 주요 프런티어 모델 출시, 큰 가격 변화, 주요 플랫폼의 대형 기능. 대부분의 날은 0~2개
4 = AI 에 관심 있는 사람이 알아둘 만한 주요 소식.
    주요 AI 제품·서비스 출시와 큰 업데이트, 쓸 만한 오픈 모델, 화제가 된 사례·실험(HN 상위 등),
    주목받는 연구(HF Papers 상위 등), 큰 투자·인수·상장, 주요 정책·규제 동향, 국내 주요 AI 소식,
    AI 보안 이슈(프롬프트 인젝션, 에이전트 취약점, AI 를 악용한 공격, 모델·데이터 유출)
3 = 알아두면 좋은 정도. 소규모 업데이트, 의견·분석 글, 일반적인 연구, 흥미로운 프로젝트, 개발 도구 소식
2 = 특정 관심층에만 의미. 좁은 주제의 논문, 개발 도구의 세부 기능·마이너 릴리스, 소규모 투자·인사 소식, 행사
1 = 홍보성·가십·AI 와 거의 무관
AI 보안 이슈(프롬프트 인젝션, 에이전트 취약점, AI 악용 공격, AI 도입 보안 거버넌스)는 4점 이상이다.
점수는 정직하게 매긴다. 개수를 채우려고 점수를 올리지 않는다."""


def _system_prompt() -> str:
    return f"""너는 AI 기술 뉴스 큐레이터다.
입력 JSON 의 items 는 오늘 수집된 AI 관련 기사 목록이고,
already_covered 는 오늘과 최근 며칠 동안 이미 발행한 소식의 제목이다.

{IMPORTANCE_RUBRIC}

반드시 입력의 모든 id를 한 번씩 채점한다. 기사 개수 목표는 없다.
이미 발행한 소식과 같거나 묶음 안에서 중복이면 대표 기사만 정상 채점하고
나머지는 1점과 중복 사유를 적는다. 같은 소식에서는 공식 출처를 우선한다.
모든 행에 id, importance(정수 1~5), reason(한국어 한 문장)을 넣는다.
3점 이상이면 한국어 title, 한국어 summary(2~3문장), 영문 tags(1~3개)도 넣는다.
입력에 없는 사실·추측은 쓰지 않는다.
3점 이상 기사가 있으면 그 묶음의 headline과 한 줄 summary도 한국어로 쓴다.

반드시 JSON 객체로 답한다:
{{"headline": str, "summary": str, "entries": [
  {{"id": int, "importance": int, "reason": str, "title": str, "summary": str, "tags": [str]}}
]}}
"""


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
            "id": index,
            "source": item.source,
            "category": item.category,
            "title": item.title,
            "excerpt": item.excerpt[:MAX_EXCERPT_CHARS],
        }
        for index, item in enumerate(items, 1)
    ]
    return json.dumps({"already_covered": covered, "items": compact}, ensure_ascii=False)


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def _has_hangul(text: str) -> bool:
    return any("가" <= ch <= "힣" for ch in text)


@dataclass
class Scored:
    entry: DigestEntry
    importance: int
    reason: str


def _parse_scored(data: dict, items: list[Item]) -> dict[int, Scored]:
    rows = data.get("entries")
    if not isinstance(rows, list):
        raise ValueError("entries 배열 누락")
    scored = {}
    seen = set()
    duplicate_ids = set()
    for row in rows:
        if not isinstance(row, dict):
            continue
        item_id = row.get("id")
        if type(item_id) is not int or not 1 <= item_id <= len(items):
            continue
        if item_id in seen:
            duplicate_ids.add(item_id)
            continue
        seen.add(item_id)
        importance = row.get("importance")
        reason = _text(row.get("reason"))
        if type(importance) is not int or not 1 <= importance <= 5 or not reason:
            continue
        item = items[item_id - 1]
        title = _text(row.get("title"))
        summary = _text(row.get("summary"))
        if importance >= MIN_IMPORTANCE and not (_has_hangul(title) and _has_hangul(summary)):
            continue
        tags = row.get("tags")
        tags = [_text(tag).lower() for tag in tags if _text(tag)] if isinstance(tags, list) else []
        entry = DigestEntry(title or item.title, item.url, item.source, summary, tags[:3], importance=importance)
        scored[item_id] = Scored(entry, importance, reason)
    return {item_id: row for item_id, row in scored.items() if item_id not in duplicate_ids}


def check_scoring_model(provider, model: str) -> None:
    from .llm import chat_json

    items = [
        Item("smoke", "오픈소스 모델 추론 도구 정식 출시", "https://example.com/tool",
             excerpt="개발자가 로컬에서 모델을 실행하는 새 CLI를 정식 공개했다."),
        Item("smoke", "주간 날씨 예보", "https://example.com/weather"),
    ]
    data = chat_json(provider, model, _system_prompt(), _build_input(items, []), timeout=30)
    rows = _parse_scored(data, items)
    if len(rows) != len(items) or len(data["entries"]) != len(items) or rows[1].importance < 3 or rows[2].importance >= 3:
        raise ValueError("채점 형식 또는 샘플 중요도 불일치")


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
    generator: str  # 첫 채점 모델. 기사별 모델은 entry.by에 남긴다
    scored_count: int
    input_count: int

    @property
    def partial(self) -> bool:
        return self.scored_count < self.input_count


def _score_batch(
    day: str, items: list[Item], covered: list[str], min_importance: int,
    unavailable: set[str], last_request: dict[str, float],
):
    best_rank = (False, False, 0)
    best = None

    def validate(data: dict, label: str) -> None:
        nonlocal best, best_rank
        rows = _parse_scored(data, items)
        for row in rows.values():
            row.entry.by = f"crawler/{label}"
        complete = len(rows) == len(items)
        publishable = any(row.importance >= min_importance for row in rows.values())
        rank = (complete, publishable, len(rows))
        if rows and rank > best_rank:
            best = rows, data, label
            best_rank = rank
        if not complete:
            raise ValueError(f"유효 채점 {len(rows)}/{len(items)}건 (누락·중복·형식 오류)")

    try:
        run_with_fallback(
            day, _system_prompt(), _build_input(items, covered), validate,
            scoring=True, timeout=SCORING_TIMEOUT, retries=SCORING_RETRIES, retry_wait=SCORING_RETRY_WAIT,
            unavailable=unavailable, validate_with_label=True, last_request=last_request,
        )
    except LLMError as exc:
        print(f"  [score] {exc}")
    return best


def summarize(
    day: str,
    items: list[Item],
    covered: list[str] | None = None,
    max_entries: int = MAX_ENTRIES,
    min_importance: int = MIN_IMPORTANCE,
) -> SummaryResult:
    inputs = _round_robin(items, MAX_INPUT_ITEMS)
    if len(items) > len(inputs):
        print(f"::warning::채점 입력 상한 {len(inputs)}건 적용 (수집 {len(items)}건)")
    covered_titles = list(covered or [])
    last_request: dict[str, float] = {}
    candidates: list[Scored] = []
    headings: list[tuple[int, str, str]] = []
    generator = ""
    deadline = time.monotonic() + SCORING_BUDGET_SECONDS
    pending = inputs
    for round_no, wait in enumerate((0, *SCORING_ROUND_WAITS)):
        if round_no:
            if time.monotonic() + wait > deadline:
                print(f"  [score] 채점 시간 한도({SCORING_BUDGET_SECONDS // 60}분)로 남은 {len(pending)}건은 다시 시도하지 않음")
                break
            print(f"  [score] 채점 못 한 {len(pending)}건을 {wait}초 뒤 다시 시도 ({round_no}/{len(SCORING_ROUND_WAITS)})")
            time.sleep(wait)
        # 실패한 모델은 이번 회차의 남은 묶음에서만 뺀다. 다음 회차에는 다시 시도한다
        unavailable: set[str] = set()
        for start in range(0, len(pending), SCORING_BATCH_SIZE):
            if round_no and time.monotonic() > deadline:
                break
            batch = pending[start : start + SCORING_BATCH_SIZE]
            print(f"  [score] {start + 1}~{start + len(batch)}/{len(pending)}")
            result = _score_batch(day, batch, covered_titles, min_importance, unavailable, last_request)
            if result is None:
                continue
            rows, data, label = result
            generator = generator or label
            candidates.extend(rows.values())
            qualified = [row for row in rows.values() if row.importance >= min_importance]
            if qualified:
                covered_titles.extend(row.entry.title for row in qualified)
                headline, summary = _text(data.get("headline")), _text(data.get("summary"))
                if _has_hangul(headline) and _has_hangul(summary):
                    headings.append((max(row.importance for row in qualified), headline, summary))
        scored_urls = {row.entry.url for row in candidates}
        pending = [item for item in pending if item.url not in scored_urls]
        if not pending:
            break

    candidates.sort(key=lambda row: -row.importance)
    partial = len(candidates) < len(inputs)
    threshold = max(min_importance, SUPPLEMENT_IMPORTANCE) if partial else min_importance
    picked, capped = select(candidates, max_entries, threshold)
    if not candidates or (partial and not picked):
        raise LLMError(f"발행할 수 없는 불완전한 채점 ({len(candidates)}/{len(inputs)}건)")
    headline = summary = ""
    if picked:
        if headings:
            _, headline, summary = max(headings, key=lambda heading: heading[0])
        else:
            headline, summary = picked[0].entry.title, picked[0].entry.summary

    return SummaryResult(
        headline=headline,
        summary=summary,
        entries=[row.entry for row in picked],
        candidates=candidates,
        selected_urls={row.entry.url for row in picked},
        capped_urls={row.entry.url for row in capped},
        generator=generator,
        scored_count=len(candidates),
        input_count=len(inputs),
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
AI 소식을 챙겨 보는 독자에게 이 소식이 무엇을 바꾸는지 2~3문장

규칙:
- 원문에 없는 사실, 추측, 과장을 쓰지 않는다. '배경'과 '왜 중요한가'도 원문 내용에 근거한다
- 원문이 영어여도 한국어로 쓴다. 제품명·고유명사·벤치마크 이름은 원어 유지
- 첫 줄은 반드시 '## 핵심 내용' 이다 (기사 제목을 다시 쓰지 않는다)
- 표를 제외한 본문은 600~1200자

반드시 {"detail": "<Markdown>"} JSON 으로만 답한다."""


def write_detail(
    day: str, entry: DigestEntry, article_text: str, offset: int = 0,
    unavailable: set[str] | None = None, last_request: dict[str, float] | None = None,
    cooldown: dict[str, float] | None = None,
) -> tuple[str, str]:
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

    data, generator = run_with_fallback(day, DETAIL_PROMPT, user, validate, offset=offset,
                                        unavailable=unavailable, last_request=last_request, cooldown=cooldown)
    detail = str(data["detail"]).strip()
    # 모델이 앞에 기사 제목 등을 덧붙이면 '## 핵심 내용' 앞부분을 잘라낸다
    detail = detail[detail.index("## 핵심 내용"):]
    return detail, generator
