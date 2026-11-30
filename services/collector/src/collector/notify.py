"""
텔레그램 알림. 하루 한 번, 그날 브리핑 요약과 링크를 보낸다.

- 환경변수: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (개인 chat id 또는 채널 @아이디)
- 보낸 날짜는 content/state/notified.json 에 기록해 중복 발송하지 않는다
- 새 페이지가 배포되기 전에 보내면 링크 미리보기가 비므로, 페이지가 열릴 때까지 기다린다
- 토큰이 로그에 남지 않도록 요청 URL 이 담긴 예외 메시지는 출력하지 않는다
"""

import html
import json
import os
import time

import httpx

from . import config, store

STATE_FILE = config.CONTENT_DIR / "state" / "notified.json"
SHOW_ITEMS = 6


class NotifyError(Exception):
    pass


def _token() -> str:
    return os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()


def _api(method: str, **payload) -> dict:
    token = _token()
    if not token:
        raise NotifyError("TELEGRAM_BOT_TOKEN 이 없습니다.")
    try:
        resp = httpx.post(f"https://api.telegram.org/bot{token}/{method}", json=payload, timeout=30)
    except httpx.HTTPError as e:
        raise NotifyError(f"텔레그램 요청 실패 ({type(e).__name__})") from None
    data = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {}
    if resp.status_code >= 400 or not data.get("ok"):
        raise NotifyError(f"텔레그램 오류 {resp.status_code}: {data.get('description', '')}")
    return data["result"]


def _load_state() -> dict:
    return json.loads(STATE_FILE.read_text("utf-8")) if STATE_FILE.exists() else {}


def _save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def briefing_url(day: str) -> str:
    return f"{config.SITE_URL.rstrip('/')}/posts/{day}/"


def build_message(day: str) -> str:
    digest = store.load_digest(day)
    if not digest or not digest.entries:
        raise NotifyError(f"{day} 다이제스트가 없습니다.")
    m, d = int(day[5:7]), int(day[8:10])
    lines = [
        f"📰 <b>{m}월 {d}일 AI 브리핑</b>",
        html.escape(digest.headline),
        "",
    ]
    for e in digest.entries[:SHOW_ITEMS]:
        has_detail = store.item_path(day, e.id).exists()
        link = f"{config.SITE_URL.rstrip('/')}{store.item_url(day, e.id)}" if has_detail else e.url
        lines.append(f'• <a href="{html.escape(link)}">{html.escape(e.title)}</a>')
    rest = len(digest.entries) - SHOW_ITEMS
    if rest > 0:
        lines.append(f"… 외 {rest}개")
    lines += ["", f'👉 <a href="{briefing_url(day)}">브리핑 전체 보기</a>']
    return "\n".join(lines)


def wait_until_live(url: str, timeout: int = 420) -> bool:
    """Vercel 배포가 끝나 페이지가 열릴 때까지 기다린다."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            if httpx.get(url, timeout=15, follow_redirects=True).status_code == 200:
                return True
        except httpx.HTTPError:
            pass
        time.sleep(20)
    return False


def send_briefing(day: str, force: bool = False, wait: bool = True) -> bool:
    """보냈으면 True, 이미 보냈거나 설정이 없어 건너뛰면 False."""
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not _token() or not chat_id:
        print("[notify] TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID 가 없어 건너뜁니다.")
        return False
    state = _load_state()
    if day in state and not force:
        print(f"[notify] {day} 은 이미 보냈습니다 (--force 로 다시 보내기).")
        return False
    digest = store.load_digest(day)
    if not force and (not digest or not digest.entries):
        # 채점이 실패한 날. 실패는 Summarize 단계가 알리므로 여기서는 에러를 겹쳐 내지 않는다
        print(f"[notify] {day} 다이제스트가 아직 없어 보내지 않습니다.")
        return False

    text = build_message(day)
    url = briefing_url(day)
    if wait and not wait_until_live(url):
        print("[notify] 페이지가 아직 열리지 않았지만 보냅니다 (미리보기가 비어 있을 수 있음).")

    result = _api(
        "sendMessage",
        chat_id=chat_id,
        text=text,
        parse_mode="HTML",
        link_preview_options={"url": url, "prefer_large_media": True},
    )
    state[day] = {"message_id": result.get("message_id"), "items": len(store.load_digest(day).entries)}
    _save_state(state)
    print(f"[notify] {day} 브리핑을 보냈습니다.")
    return True


def list_chats() -> list[dict]:
    """봇이 받은 최근 메시지에서 chat id 를 모은다 (개인 대화·그룹·채널)."""
    chats: dict[str, dict] = {}
    for upd in _api("getUpdates", limit=100):
        msg = upd.get("message") or upd.get("channel_post") or upd.get("my_chat_member") or {}
        chat = msg.get("chat")
        if chat:
            name = chat.get("title") or " ".join(filter(None, [chat.get("first_name"), chat.get("last_name")]))
            chats[str(chat["id"])] = {
                "id": chat["id"],
                "type": chat.get("type"),
                "name": name,
                "username": chat.get("username"),
            }
    return list(chats.values())
