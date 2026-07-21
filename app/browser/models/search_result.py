from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse, urlunparse


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def normalize_url(url: str) -> str:
    if not url:
        return ""

    parsed = urlparse(url.strip())

    scheme = parsed.scheme.lower() or "https"
    netloc = parsed.netloc.lower()

    if netloc.startswith("www."):
        netloc = netloc[4:]

    path = parsed.path.rstrip("/")

    return urlunparse(
        (
            scheme,
            netloc,
            path,
            "",
            parsed.query,
            "",
        )
    )


def content_hash(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


@dataclass(slots=True)
class SearchMetadata:
    provider: str = ""
    query: str = ""
    language: str = ""
    region: str = ""
    took_ms: int = 0
    cached: bool = False
    created_at: datetime = field(default_factory=utc_now)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "provider": self.provider,
            "query": self.query,
            "language": self.language,
            "region": self.region,
            "took_ms": self.took_ms,
            "cached": self.cached,
            "created_at": self.created_at.isoformat(),
        }


@dataclass(slots=True)
class SearchSource:
    title: str
    url: str
    snippet: str = ""
    favicon: str = ""
    language: str = ""
    region: str = ""
    score: float = 0.0
    provider_score: float = 0.0
    confidence: float = 0.0

    canonical_url: str = field(init=False)
    duplicate_id: str = field(init=False)
    hash: str = field(init=False)

    def __post_init__(self) -> None:
        self.canonical_url = normalize_url(self.url)
        self.duplicate_id = self.canonical_url
        self.hash = content_hash(
            f"{self.title}|{self.snippet}|{self.canonical_url}"
        )

    def clone(self) -> "SearchSource":
        return replace(self)

    def merge(self, other: "SearchSource") -> "SearchSource":
        if other.score > self.score:
            self.score = other.score

        if other.provider_score > self.provider_score:
            self.provider_score = other.provider_score

        if other.confidence > self.confidence:
            self.confidence = other.confidence

        if len(other.snippet) > len(self.snippet):
            self.snippet = other.snippet

        if other.favicon:
            self.favicon = other.favicon

        return self

    def markdown(self) -> str:
        return (
            f"### {self.title}\n\n"
            f"{self.snippet}\n\n"
            f"{self.url}\n"
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "url": self.url,
            "canonical_url": self.canonical_url,
            "snippet": self.snippet,
            "favicon": self.favicon,
            "language": self.language,
            "region": self.region,
            "score": self.score,
            "provider_score": self.provider_score,
            "confidence": self.confidence,
            "duplicate_id": self.duplicate_id,
            "hash": self.hash,
        }


@dataclass(slots=True)
class SearchImage:
    title: str
    image_url: str
    source_url: str
    width: int = 0
    height: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "image_url": self.image_url,
            "source_url": self.source_url,
            "width": self.width,
            "height": self.height,
        }


@dataclass(slots=True)
class SearchNews:
    title: str
    url: str
    source: str = ""
    published: Optional[datetime] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "url": self.url,
            "source": self.source,
            "published": (
                self.published.isoformat()
                if self.published
                else None
            ),
        }

@dataclass(slots=True)
class SearchVideo:
    title: str
    url: str
    thumbnail: str = ""
    duration: int = 0
    channel: str = ""
    published: Optional[datetime] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "url": self.url,
            "thumbnail": self.thumbnail,
            "duration": self.duration,
            "channel": self.channel,
            "published": (
                self.published.isoformat()
                if self.published else None
            ),
        }


@dataclass(slots=True)
class SearchResult:
    source: SearchSource
    position: int = 0
    provider: str = ""
    tags: List[str] = field(default_factory=list)

    def markdown(self) -> str:
        return self.source.markdown()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position,
            "provider": self.provider,
            "tags": list(self.tags),
            "source": self.source.to_dict(),
        }


@dataclass(slots=True)
class SearchResponse:
    metadata: SearchMetadata
    results: List[SearchResult] = field(default_factory=list)
    images: List[SearchImage] = field(default_factory=list)
    news: List[SearchNews] = field(default_factory=list)
    videos: List[SearchVideo] = field(default_factory=list)

    def __len__(self) -> int:
        return len(self.results)

    def __iter__(self):
        return iter(self.results)

    def add_result(self, result: SearchResult) -> None:
        self.results.append(result)

    def sort(self) -> None:
        self.results.sort(
            key=lambda item: item.source.score,
            reverse=True,
        )

    def markdown(self) -> str:
        return "\n\n".join(
            result.markdown()
            for result in self.results
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "metadata": self.metadata.to_dict(),
            "results": [
                result.to_dict()
                for result in self.results
            ],
            "images": [
                image.to_dict()
                for image in self.images
            ],
            "news": [
                item.to_dict()
                for item in self.news
            ],
            "videos": [
                video.to_dict()
                for video in self.videos
            ],
        }


    def to_json(self) -> str:
        import json
        return json.dumps(
            self.to_dict(),
            ensure_ascii=False,
            indent=2,
            default=str,
        )

    def clone(self) -> "SearchResponse":
        return replace(self)

    def merge(self, other: "SearchResponse") -> "SearchResponse":
        existing = {
            r.source.duplicate_id: r
            for r in self.results
        }

        for result in other.results:
            key = result.source.duplicate_id

            if key in existing:
                existing[key].source.merge(result.source)
            else:
                self.results.append(result)
                existing[key] = result

        self.images.extend(other.images)
        self.news.extend(other.news)
        self.videos.extend(other.videos)

        self.sort()
        return self

    def unique(self) -> "SearchResponse":
        unique_results: List[SearchResult] = []
        seen: set[str] = set()

        for result in self.results:
            key = result.source.duplicate_id
            if key in seen:
                continue

            seen.add(key)
            unique_results.append(result)

        self.results = unique_results
        return self

    def top(self, limit: int = 10) -> List[SearchResult]:
        self.sort()
        return self.results[:limit]

    @property
    def providers(self) -> List[str]:
        return sorted(
            {
                r.provider
                for r in self.results
                if r.provider
            }
        )

    @property
    def total_results(self) -> int:
        return len(self.results)

    @property
    def is_empty(self) -> bool:
        return len(self.results) == 0

    def clear(self) -> None:
        self.results.clear()
        self.images.clear()
        self.news.clear()
        self.videos.clear()

