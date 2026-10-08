"""원문 본문 추출. 상세 내용은 이 본문에 있는 사실만으로 쓴다."""

import httpx
import trafilatura

from .fetch import USER_AGENT

MIN_CHARS = 400  # 이보다 짧으면 차단 페이지·목록 페이지로 보고 버린다
MAX_CHARS = 8000


def fetch_article(url: str, timeout: float = 20) -> str | None:
    """본문 텍스트를 돌려준다. 실패하거나 너무 짧으면 None."""
    try:
        resp = httpx.get(url, headers={"User-Agent": USER_AGENT}, follow_redirects=True, timeout=timeout)
        if resp.status_code >= 400:
            return None
        text = trafilatura.extract(resp.text, include_comments=False, include_tables=False) or ""
    except Exception:
        return None
    text = text.strip()
    return text[:MAX_CHARS] if len(text) >= MIN_CHARS else None
