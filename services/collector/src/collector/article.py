"""원문 페이지에서 본문(표 포함)과 대표 이미지(og:image)를 뽑는다. 상세 내용은 이 본문에 있는 사실만으로 쓴다."""

from dataclasses import dataclass
from urllib.parse import urljoin

import httpx
import trafilatura

from .fetch import USER_AGENT

MIN_CHARS = 400  # 이보다 짧으면 차단 페이지·목록 페이지로 보고 버린다
MAX_CHARS = 12000  # 벤치마크·가격 표까지 담을 수 있게


@dataclass
class Page:
    text: str | None  # 본문 Markdown (표 포함). 없거나 너무 짧으면 None
    image: str | None  # 대표 이미지 절대 URL (이미지는 내려받지 않고 주소만 쓴다)


def _dedupe_blocks(md: str) -> str:
    """반응형 페이지는 같은 표·문단을 두 번 렌더링하는 경우가 있어 중복 블록을 지운다."""
    seen, out = set(), []
    for block in md.split("\n\n"):
        key = block.strip()
        if key and key in seen:
            continue
        seen.add(key)
        out.append(block)
    return "\n\n".join(out)


def fetch_page(url: str, timeout: float = 20) -> Page:
    try:
        resp = httpx.get(url, headers={"User-Agent": USER_AGENT}, follow_redirects=True, timeout=timeout)
        if resp.status_code >= 400:
            return Page(None, None)
        html = resp.text
        text = trafilatura.extract(
            html, output_format="markdown", include_tables=True, include_comments=False
        ) or ""
        meta = trafilatura.extract_metadata(html)
    except Exception:
        return Page(None, None)

    text = _dedupe_blocks(text.strip())
    image = meta.image if meta and meta.image else None
    if image:
        image = urljoin(str(resp.url), image)
        if not image.startswith(("http://", "https://")):
            image = None
    return Page(text[:MAX_CHARS] if len(text) >= MIN_CHARS else None, image)


def fetch_article(url: str, timeout: float = 20) -> str | None:
    """본문 텍스트만. 실패하거나 너무 짧으면 None."""
    return fetch_page(url, timeout).text
