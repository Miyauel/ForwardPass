"""
파이프라인은 두 단계로 나뉜다.

  collect   : 소스 수집 → content/raw/YYYY-MM-DD.json
  summarize : raw JSON → LLM 요약 → content/news/YYYY-MM-DD.md

summarize 단계는 Claude/Codex 가 대신할 수 있다 (AGENTS.md 참고).

보조 명령
  recent    : 최근 발행된 항목 목록 (에이전트가 중복을 피하려고 먼저 본다)
  validate  : 다이제스트의 형식·중복 검사 (커밋 전 필수)
  check     : LLM 제공자 키·모델 동작 확인
  notify    : 오늘 브리핑을 텔레그램으로 발송 (하루 한 번, --dry-run 으로 미리보기)
  telegram-chats : TELEGRAM_CHAT_ID 찾기

  merge     : 에이전트(Claude/Codex)가 쓴 항목을 오늘 다이제스트에 보탠다 (상세 포함 가능)
  article   : 원문 본문·대표 이미지 추출 (상세를 쓸 때 참고)
  images    : 오늘 항목들의 대표 이미지(og:image) 주소 채우기

다이제스트는 하루 하나이고, 자체 크롤링·Claude·Codex 가 차례로 항목을 보탠다.
보탤 때마다 오늘 이미 있는 URL 과 최근 7일 발행 URL 은 자동으로 빠진다.
collect 는 오늘 raw 가 이미 있으면 건너뛴다 (--force 로 다시 수집).
summarize 는 오늘 크롤러 항목이 이미 있으면 건너뛴다 (--force 로 다시 요약).
"""

import argparse
import sys
import time

from . import config, store
from .fetch import fetch_all


def cmd_collect(day: str, force: bool = False, backfill: bool = False) -> int:
    print(f"[collect] {day}" + (" (backfill)" if backfill else ""))
    if store.raw_path(day).exists() and not force:
        print("[collect] 해당 날짜 raw 가 이미 있어 건너뜁니다 (--force 로 다시 수집).")
        return 0
    seen = {store.normalize_url(u) for u in store.recent_urls(day)}
    if backfill:
        # 지난 날짜를 채울 때는 이후 날짜에 이미 발행된 항목도 제외한다
        seen |= {store.normalize_url(e.url) for e in store.published_entries(day, 0, include_future=True)}
    items = []
    for it in fetch_all(backfill_day=day if backfill else None):
        key = store.normalize_url(it.url) if it.url else ""
        if key and key not in seen:
            seen.add(key)
            items.append(it)
    store.save_raw(day, items)
    print(f"[collect] {len(items)} items -> {store.raw_path(day).relative_to(config.ROOT)}")
    return 0


def _print_merge(label: str, result) -> None:
    for e in result.added:
        print(f"  [add]  {e.title}")
    for title in result.detailed:
        print(f"  [detail] {title}")
    for title, reason in result.skipped:
        print(f"  [skip] {title} — {reason}")
    print(f"[{label}] 추가 {len(result.added)}, 건너뜀 {len(result.skipped)}, "
          f"오늘 총 {len(result.digest.entries)}개 -> {store.news_path(result.digest.date).relative_to(config.ROOT)}")


SUPPLEMENT_ENTRIES = 5  # 이미 다이제스트가 있을 때 크롤러가 보태는 최대 개수


def cmd_summarize(day: str, force: bool = False) -> int:
    """자체 크롤링 결과를 무료 LLM 으로 요약해 오늘 다이제스트에 보탠다."""
    from .llm import LLMError
    from .summarize import MAX_ENTRIES, MIN_IMPORTANCE, SUPPLEMENT_IMPORTANCE, summarize

    if not store.raw_path(day).exists():
        print(f"[summarize] raw 파일이 없습니다: {day}. 먼저 collect 를 실행하세요.")
        return 1
    if force and store.news_path(day).exists():
        store.news_path(day).unlink()

    existing = store.load_digest(day)
    # 보조 예약 실행·수동 재실행이 같은 raw 로 항목을 또 보태지 않게 한다
    recovering = bool(existing and store.selection_is_partial(day))
    if existing and not recovering and any(e.by.startswith("crawler/") for e in existing.entries):
        print("[summarize] 오늘 크롤러 항목이 이미 있어 건너뜁니다 (--force 로 다시 요약).")
        return 0
    taken = {store.normalize_url(e.url) for e in existing.entries} if existing else set()
    items = [it for it in store.load_raw(day) if store.normalize_url(it.url) not in taken]
    # 새 브리핑은 3점 이상 모두, 다른 주체가 이미 쓴 날엔 4점 이상인 빠진 소식만 조금 보탠다
    room = config.MAX_DAILY_ENTRIES - (len(existing.entries) if existing else 0)
    if recovering:
        crawler_count = sum(e.by.startswith("crawler/") for e in existing.entries)
        max_entries = min(room, MAX_ENTRIES - crawler_count)
        min_importance = MIN_IMPORTANCE
    else:
        max_entries = min(SUPPLEMENT_ENTRIES if existing else MAX_ENTRIES, room)
        min_importance = SUPPLEMENT_IMPORTANCE if existing else MIN_IMPORTANCE
    if not items or max_entries <= 0:
        print("[summarize] 새로 요약할 항목이 없거나 오늘 항목이 가득 차 건너뜁니다.")
        return 0
    covered = [e.title for e in store.published_entries(day, include_today=True)]
    try:
        result = summarize(day, items, covered=covered, max_entries=max_entries, min_importance=min_importance)
    except LLMError as e:
        print(f"[summarize] 실패: {e}")
        return 1
    if result.partial:
        print(f"::warning::일부 채점만 완료 ({result.scored_count}/{result.input_count}건). "
              "검증된 소식만 발행하고 다음 실행에서 보완합니다.")
    counts = {n: sum(1 for c in result.candidates if c.importance == n) for n in (5, 4, 3)}
    print(f"[summarize] 후보 {len(result.candidates)}개 채점 (5점 {counts[5]}, 4점 {counts[4]}, 3점 {counts[3]})"
          f" → 발행 {len(result.entries)}개")
    if result.capped_urls and not existing:  # 보탬 모드의 5개 제한은 의도된 것이라 경고하지 않는다
        # GitHub Actions 경고로 표시된다. 자주 뜨면 점수가 부풀려졌다는 신호라 기준을 점검한다
        print(f"::warning::중요도 {min_importance}점 이상 {len(result.entries) + len(result.capped_urls)}개 중"
              f" 상한 {max_entries}개만 발행했습니다 ({len(result.capped_urls)}개 제외)."
              f" content/state/selection/{day}.json 에서 확인하세요.")
    if not result.entries:
        store.save_selection(day, result, by=f"crawler/{result.generator}")
        print(f"[summarize] 발행 기준(중요도 {min_importance}점 이상)을 넘는 새 소식이 없습니다.")
        return 0

    # 이미 다른 주체가 쓴 다이제스트가 있으면 헤드라인은 유지하고 항목만 보탠다
    merged = store.merge_entries(
        day, result.entries, by=f"crawler/{result.generator}",
        headline=None if existing else result.headline,
        summary=None if existing else result.summary,
    )
    store.save_selection(day, result, by=f"crawler/{result.generator}")
    _print_merge("summarize", merged)
    _write_details(day, merged.added)
    cmd_images(day)
    return 0


def cmd_images(day: str) -> int:
    """오늘 다이제스트에서 대표 이미지가 없는 항목에 원문 og:image 주소를 채운다."""
    from .article import fetch_page

    digest = store.load_digest(day)
    if not digest:
        print(f"[images] 다이제스트가 없습니다: {day}")
        return 1
    found = 0
    for e in digest.entries:
        if e.image:
            continue
        image = fetch_page(e.url).image
        if image:
            e.image = image
            store.set_item_image(day, e)
            found += 1
    store.save_digest(digest)
    missing = sum(1 for e in digest.entries if not e.image)
    print(f"[images] 새로 찾음 {found}, 이미지 없음 {missing} (없으면 사이트가 기본 카드로 대체)")
    return 0


DETAIL_BUDGET_SECONDS = 20 * 60  # 상세 작성 전체 시간 예산. 넘으면 남은 항목은 요약만 발행한다


def _write_details(day: str, entries) -> None:
    """
    추가된 항목마다 원문 본문을 가져와 상세를 쓴다. 실패한 항목은 요약만 남는다.
    느린 제공자가 걸린 날에도 발행이 늦어지지 않게 시간 예산을 둔다
    (상세가 빠진 항목은 Claude·Codex 가 같은 URL 로 detail 만 보내 나중에 붙일 수 있다).
    """
    from .article import fetch_article
    from .summarize import write_detail

    deadline = time.monotonic() + DETAIL_BUDGET_SECONDS
    unavailable: set[str] = set()
    cooldown: dict[str, float] = {}  # 503·429 로 실패한 모델은 잠시만 쉬고 다음 항목에서 다시 쓴다
    last_request: dict[str, float] = {}
    for i, e in enumerate(entries):
        if time.monotonic() > deadline:
            print(f"  [detail skip] 시간 예산({DETAIL_BUDGET_SECONDS // 60}분) 초과로 남은 {len(entries) - i}개는 요약만 발행")
            break
        text = fetch_article(e.url)
        if not text:
            print(f"  [detail skip] {e.title} — 원문 본문을 가져오지 못함")
            continue
        try:
            detail, generator = write_detail(day, e, text, offset=i, unavailable=unavailable,
                                             last_request=last_request, cooldown=cooldown)
        except Exception as ex:
            print(f"  [detail fail] {e.title} — {str(ex)[:80]}")
            continue
        if store.attach_detail(day, e.url, detail, f"crawler/{generator}"):
            print(f"  [detail] {e.title}")


def cmd_article(url: str | None) -> int:
    """원문 본문·대표 이미지 추출 결과를 출력한다 (에이전트가 상세를 쓸 때 참고용)."""
    from .article import fetch_page

    if not url:
        print("[article] --url 이 필요합니다.")
        return 2
    page = fetch_page(url)
    print(f"[image] {page.image or '-'}\n")
    print(page.text if page.text else "[article] 본문을 가져오지 못했습니다 (차단·짧은 페이지). 다른 출처를 찾아보세요.")
    return 0 if page.text else 1


def cmd_merge(day: str, file: str | None, by: str | None) -> int:
    """
    에이전트(Claude/Codex)가 쓴 항목 JSON 을 오늘 다이제스트에 보탠다.
    JSON: {"headline"?: str, "summary"?: str,
           "entries": [{"title", "url", "source", "summary", "tags": [..], "detail"?: str, "importance"?: int}]}
    오늘 이미 있는 URL 이라도 상세가 없으면 detail 만 붙는다.
    importance 5 항목은 맨 위에, 나머지는 맨 아래에 붙는다.
    """
    import json
    from pathlib import Path

    from .models import DigestEntry

    if not file or not by:
        print("[merge] --file 과 --by 가 필요합니다. 예: collector merge --by claude --file /tmp/claude.json")
        return 2
    data = json.loads(Path(file).read_text("utf-8"))
    fields = ("title", "url", "source", "summary", "tags", "detail", "image", "importance")
    entries = [DigestEntry(**{k: e[k] for k in fields if k in e}) for e in data.get("entries", [])]
    try:
        merged = store.merge_entries(day, entries, by=by, headline=data.get("headline"), summary=data.get("summary"))
    except (ValueError, TypeError) as e:
        print(f"[merge] 실패: {e}")
        return 1
    _print_merge("merge", merged)
    return 0


def cmd_recent(day: str, days: int) -> int:
    entries = store.published_entries(day, days, include_today=True)
    print(f"[recent] {day} 포함 최근 {days}일간 발행된 항목 {len(entries)}개 (날짜, 작성, 제목, URL)")
    for e in entries:
        print(f"{e.date}	{e.by}	{e.title}	{e.url}")
    return 0


def cmd_validate(day: str) -> int:
    errors, warnings = store.validate_digest(day)
    for w in warnings:
        print(f"  [warn]  {w}")
    for e in errors:
        print(f"  [error] {e}")
    print(f"[validate] {day}: " + ("통과" if not errors else f"실패 ({len(errors)}건)"))
    return 1 if errors else 0


def cmd_notify(day: str, force: bool = False, dry_run: bool = False) -> int:
    """오늘 브리핑을 텔레그램으로 보낸다 (하루 한 번)."""
    from .notify import NotifyError, build_message, send_briefing

    try:
        if dry_run:
            print(build_message(day))
            return 0
        send_briefing(day, force=force)
    except NotifyError as e:
        print(f"[notify] 실패: {e}")
        return 1
    return 0


def cmd_telegram_chats() -> int:
    """봇에게 온 최근 메시지에서 TELEGRAM_CHAT_ID 로 쓸 값을 찾는다."""
    from .notify import NotifyError, _api, list_chats

    try:
        me = _api("getMe")
        hook = _api("getWebhookInfo")
        print(f"[telegram] 등록된 토큰의 봇: @{me.get('username')} ({me.get('first_name')})")
        if hook.get("url"):
            print("[telegram] 이 봇에 웹훅이 설정되어 있어 메시지 조회가 막힙니다. BotFather 나 deleteWebhook 으로 해제하세요.")
        chats = list_chats()
    except NotifyError as e:
        print(f"[telegram] 실패: {e}")
        return 1
    if not chats:
        print("[telegram] 받은 메시지가 없습니다. 봇에게 아무 메시지나 보내거나(개인),"
              " 봇을 관리자로 넣은 채널에 글을 하나 올린 뒤 다시 실행하세요.")
        return 1
    for c in chats:
        handle = f"@{c['username']}" if c.get("username") else "-"
        print(f"  type={c['type']:<10} chat_id={c['id']:<16} 이름={c['name']}  아이디={handle}")
    print()
    print("위 chat_id 를 GitHub Secret TELEGRAM_CHAT_ID 로 등록하세요 (공개 채널은 @아이디도 가능).")
    return 0


def cmd_check(day: str) -> int:
    """
    키가 설정된 제공자마다 짧은 요청을 보내 동작 여부를 확인한다.
    이 키로 쓸 수 있는 모델 이름 목록도 출력한다 (providers.yaml 에 넣을 모델이 실제로 있는지 확인용).
    """
    from .llm import chat_json, list_models, load_providers
    from .summarize import check_scoring_model

    providers = load_providers()
    active = [p for p in providers if p.api_key]
    scoring_ok = False
    for p in providers:
        if not p.api_key:
            reason = "형식 오류 (공백·한글 포함)" if p.raw_key else "없음"
            print(f"  [skip] {p.name}: {p.key_env} {reason}")
            continue
        # 상세용 models 와 채점용 scoring_models 를 모두 확인한다
        for model in dict.fromkeys(p.models + (p.scoring_models or [])):
            try:
                if model in p.models_for(scoring=True):
                    check_scoring_model(p, model)
                    scoring_ok = True
                else:
                    chat_json(p, model, "JSON 으로만 답한다.", '{"ok": true} 를 그대로 출력', timeout=30)
                print(f"  [ok]   {p.name}/{model}")
            except Exception as e:
                print(f"  [fail] {p.name}/{model}: {str(e)[:120]}")
        try:
            ids = list_models(p)
            if p.name == "openrouter":  # 유료 모델까지 수백 개라 무료만
                ids = [i for i in ids if i.endswith(":free") or i == "openrouter/free"]
            print(f"  [models] {p.name} ({len(ids)}개): {', '.join(ids)}")
        except Exception as e:
            print(f"  [models] {p.name}: 목록 조회 실패 ({str(e)[:80]})")

    order = " → ".join(f"{p.name}/{model}" for p in active for model in p.models_for(scoring=True))
    print(f"\n{day} 채점 시도 순서: {order or '(없음)'}")
    return 0 if scoring_ok else 1


def main() -> None:
    parser = argparse.ArgumentParser(prog="collector")
    parser.add_argument("command", choices=["collect", "summarize", "run", "merge", "article", "images", "recent", "validate", "check", "notify", "telegram-chats"])
    parser.add_argument("--date", default=config.today_kst(), help="YYYY-MM-DD (기본: 오늘 KST)")
    parser.add_argument("--force", action="store_true", help="이미 있는 raw/news 를 덮어쓴다")
    parser.add_argument("--backfill", action="store_true", help="collect: 지난 날짜를 과거 데이터 경로로 수집")
    parser.add_argument("--days", type=int, default=config.DEDUPE_DAYS, help="recent 조회 기간")
    parser.add_argument("--file", help="merge 할 항목 JSON 경로")
    parser.add_argument("--by", help="merge 작성 주체 (claude, codex 등)")
    parser.add_argument("--url", help="article 대상 URL")
    parser.add_argument("--dry-run", action="store_true", help="notify: 보내지 않고 메시지만 출력")
    args = parser.parse_args()

    commands = {
        "collect": lambda: cmd_collect(args.date, args.force, args.backfill),
        "summarize": lambda: cmd_summarize(args.date, args.force),
        "run": lambda: cmd_collect(args.date, args.force) or cmd_summarize(args.date, args.force),
        "merge": lambda: cmd_merge(args.date, args.file, args.by),
        "article": lambda: cmd_article(args.url),
        "images": lambda: cmd_images(args.date),
        "recent": lambda: cmd_recent(args.date, args.days),
        "validate": lambda: cmd_validate(args.date),
        "check": lambda: cmd_check(args.date),
        "notify": lambda: cmd_notify(args.date, args.force, args.dry_run),
        "telegram-chats": cmd_telegram_chats,
    }
    sys.exit(commands[args.command]())


if __name__ == "__main__":
    main()
