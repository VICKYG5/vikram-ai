"""
Base Search Provider
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.capabilities.browser.models import SearchResponse


class SearchProvider(ABC):
    name = "base"

    @abstractmethod
    async def search(self, query: str) -> SearchResponse:
        raise NotImplementedError
