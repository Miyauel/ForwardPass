"""원문 페이지에서 본문과 대표 이미지(og:image)를 뽑는다. 상세 내용은 이 본문에 있는 사실만으로 쓴다."""

from dataclasses import dataclass
from urllib.parse import urljoin

import httpx
import trafilatura

from .fetch import USER_AGENT

MIN_CHARS = 400  # 이보다 짧으면 차단 페이지·목록 페이지로 보고 버린다
MAX_CHARS = 8000


@dataclass
class Page:
    text: str | None  # 본문 (없거나 너무 짧으면 None)
    image: str | None  # 대표 이미지 절대 URL (이미지는 내려받지 않고 주소만 쓴다)


def fetch_page(url: str, timeout: float = 20) -> Page:
    try:
        resp = httpx.get(url, headers={"User-Agent": USER_AGENT}, follow_redirects=True, timeout=timeout)
        if resp.status_code >= 400:
            return Page(None, None)
        html = resp.text
        text = (trafilatura.extract(html, include_comments=False, include_tables=False) or "").strip()
        meta = trafilatura.extract_metadata(html)
    except Exception:
        return Page(None, None)

    image = meta.image if meta and meta.image else None
    if image:
        image = urljoin(str(resp.url), image)
        if not image.startswith(("http://", "https://")):
            image = None
    return Page(text[:MAX_CHARS] if len(text) >= MIN_CHARS else None, image)


def fetch_article(url: str, timeout: float = 20) -> str | None:
    """본문 텍스트만. 실패하거나 너무 짧으면 None."""
    return fetch_page(url, timeout).text
