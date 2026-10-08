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
        return list(seen)[:10]

    @property
    def generator(self) -> str:
        """항목 작성 주체들을 순서대로 모은 것. 예: "crawler/gemini/gemini-flash-latest, claude" """
        seen: dict[str, None] = {}
        for e in self.entries:
            if e.by:
                seen.setdefault(e.by, None)
        return ", ".join(seen) or "unknown"
