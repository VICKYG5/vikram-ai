"""
DuckDuckGo Provider (placeholder)
"""

from __future__ import annotations

from app.capabilities.browser.models import SearchResponse
from app.capabilities.browser.providers.base import SearchProvider


class DuckDuckGoProvider(SearchProvider):
    name = "duckduckgo"

    async def search(self, query: str) -> SearchResponse:
        return SearchResponse(
            provider=self.name,
            query=query,
            results=[],
            metadata={"status": "placeholder"},
        )
