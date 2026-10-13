import hashlib
from dataclasses import asdict, dataclass, field


@dataclass
class Item:
    """수집 단계 산출물 (content/raw/*.json 의 한 항목)"""

    source: str
    title: str
    url: str
    published: str | None = None  # ISO 8601
    excerpt: str = ""
    category: str = "news"  # news | research | repo | model | community

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class DigestEntry:
    title: str
    url: str
    source: str
    summary: str
    tags: list[str] = field(default_factory=list)
    by: str = ""  # 작성 주체: crawler/<provider>/<model> | claude | codex
    detail: str = ""  # 상세 페이지 본문 (Markdown). 없으면 상세 페이지를 만들지 않는다
    image: str = ""  # 원문 대표 이미지 URL (og:image). 내려받지 않고 원본 주소를 그대로 쓴다
    importance: int = 0  # merge 때만 쓴다: 5점 항목은 맨 위에 놓인다 (파일에는 저장하지 않음)

    @property
    def id(self) -> str:
        """상세 페이지 주소용 고정 id (URL 기반)"""
        from .store import normalize_url  # 순환 import 회피

        return hashlib.sha1(normalize_url(self.url).encode()).hexdigest()[:8]


@dataclass
class Digest:
    """하루치 다이제스트 (content/news/*.md). 여러 작성 주체가 항목을 보탠다."""

    date: str
    headline: str
    summary: str
    entries: list[DigestEntry]

    @property
    def tags(self) -> list[str]:
        seen: dict[str, None] = {}
        for e in self.entries:
            for t in e.tags:
                seen.setdefault(t.lower(), None)
        return list(seen)  # 상한 없음: 모든 소식 태그에 태그 페이지가 생기게

    @property
    def image(self) -> str:
        """대표 이미지: 이미지가 있는 첫 항목 (목록 썸네일용)"""
        return next((e.image for e in self.entries if e.image), "")

    @property
    def generator(self) -> str:
        """항목 작성 주체들을 순서대로 모은 것. 예: "crawler/gemini/gemini-flash-latest, claude" """
        seen: dict[str, None] = {}
        for e in self.entries:
            if e.by:
                seen.setdefault(e.by, None)
        return ", ".join(seen) or "unknown"
