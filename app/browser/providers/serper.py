"""
Serper Search Provider
"""

from __future__ import annotations

import asyncio

import requests

from app.browser.models.search_result import (
    SearchMetadata,
    SearchResponse,
    SearchResult,
    SearchSource,
)
from app.browser.providers.base import BrowserProvider
from app.config.settings import settings


class SerperProvider(BrowserProvider):
    name = "serper"
    priority = 5

    async def search(
        self,
        query: str,
        max_results: int = 10,
        **kwargs,
    ) -> SearchResponse:

        def _search() -> SearchResponse:
            api_key = settings.serper_api_key
            if not api_key:
                raise RuntimeError("SERPER_API_KEY not configured.")

            response = requests.post(
                "https://google.serper.dev/search",
                headers={
                    "X-API-KEY": api_key,
                    "Content-Type": "application/json",
                },
                json={
                    "q": query,
                    "num": max_results,
                },
                timeout=20,
            )

            response.raise_for_status()
            data = response.json()

            result = SearchResponse(
                metadata=SearchMetadata(
                    provider=self.name,
                    query=query,
                )
            )

            for index, item in enumerate(
                data.get("organic", []),
                start=1,
            ):
                result.add_result(
                    SearchResult(
                        position=index,
                        provider=self.name,
                        source=SearchSource(
                            title=item.get("title", ""),
                            url=item.get("link", ""),
                            snippet=item.get("snippet", ""),
                        ),
                    )
                )

            result.sort()
            return result

        return await asyncio.to_thread(_search)
