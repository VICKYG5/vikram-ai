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

    def __init__(self, ttl_seconds: int = 300):
        self.ttl_seconds = ttl_seconds
        self._data: Dict[str, CacheEntry] = {}
        self._hits = 0
        self._misses = 0
        self._lock = RLock()

    def get(self, key: str) -> Optional[SearchResponse]:
        with self._lock:
            entry = self._data.get(key)

            if entry is None:
                self._misses += 1
                return None

            if entry.expired:
                self._misses += 1
                del self._data[key]
                return None

            self._hits += 1
            return entry.response.clone()

    def put(self, key: str, response: SearchResponse):
        with self._lock:
            self._data[key] = CacheEntry(
                response.clone(),
                utc_now() + timedelta(seconds=self.ttl_seconds),
            )

    def delete(self, key: str):
        with self._lock:
            self._data.pop(key, None)

    def clear(self):
        with self._lock:
            self._data.clear()
            self._hits = 0
            self._misses = 0

    def cleanup(self):
        removed = 0

        with self._lock:
            for key in list(self._data):
                if self._data[key].expired:
                    del self._data[key]
                    removed += 1

        return removed

    @property
    def stats(self):
        return {
            "entries": len(self._data),
            "hits": self._hits,
            "misses": self._misses,
            "ttl": self.ttl_seconds,
        }

    def __len__(self):
        return len(self._data)


browser_cache = BrowserCache()
