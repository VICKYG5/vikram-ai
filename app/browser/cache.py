"""
Browser Cache
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from threading import RLock
from typing import Dict, Optional

from app.browser.models.search_result import SearchResponse


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(slots=True)
class CacheEntry:
    response: SearchResponse
    expires_at: datetime

    @property
    def expired(self) -> bool:
        return utc_now() >= self.expires_at


class BrowserCache:
    """
    Simple in-memory TTL cache.
    """

    def __init__(self, ttl_seconds: int = 300) -> None:
        self.ttl_seconds = ttl_seconds
        self._data: Dict[str, CacheEntry] = {}
        self._lock = RLock()

    def get(self, key: str) -> Optional[SearchResponse]:
        with self._lock:
            entry = self._data.get(key)

            if entry is None:
                return None

            if entry.expired:
                self._data.pop(key, None)
                return None

            return entry.response.clone()

    def put(
        self,
        key: str,
        response: SearchResponse,
    ) -> None:
        with self._lock:
            self._data[key] = CacheEntry(
                response=response.clone(),
                expires_at=utc_now()
                + timedelta(seconds=self.ttl_seconds),
            )

    def delete(self, key: str) -> None:
        with self._lock:
            self._data.pop(key, None)

    def clear(self) -> None:
        with self._lock:
            self._data.clear()

    def cleanup(self) -> int:
        removed = 0

        with self._lock:
            for key in list(self._data.keys()):
                if self._data[key].expired:
                    del self._data[key]
                    removed += 1

        return removed

    def __len__(self) -> int:
        return len(self._data)


browser_cache = BrowserCache()

