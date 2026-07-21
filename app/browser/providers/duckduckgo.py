"""
DuckDuckGo Browser Provider
"""

from __future__ import annotations

import asyncio

from ddgs import DDGS

from app.browser.models.search_result import (
    SearchMetadata,
    SearchResponse,
    SearchResult,
    SearchSource,
)
from app.browser.providers.base import BrowserProvider


class DuckDuckGoProvider(BrowserProvider):
    name = "duckduckgo"
    priority = 10

    async def search(
        self,
        query: str,
        max_results: int = 10,
        **kwargs,
    ) -> SearchResponse:

        def _search() -> SearchResponse:
            response = SearchResponse(
                metadata=SearchMetadata(
                    provider=self.name,
                    query=query,
                )
            )

            with DDGS() as ddgs:
                for index, item in enumerate(
                    ddgs.text(query, max_results=max_results),
                    start=1,
                ):
                    response.add_result(
                        SearchResult(
                            position=index,
                            provider=self.name,
                            source=SearchSource(
                                title=item.get("title", ""),
                                url=item.get("href", ""),
                                snippet=item.get("body", ""),
                            ),
                        )
                    )

            response.sort()
            return response

        return await asyncio.to_thread(_search)
