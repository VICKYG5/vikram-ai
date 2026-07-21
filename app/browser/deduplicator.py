"""
Browser Deduplicator
"""
from __future__ import annotations

from typing import Dict

from app.browser.models.search_result import (
    SearchResponse,
    SearchResult,
)


class BrowserDeduplicator:
    """
    Removes duplicate search results using canonical URLs.
    """

    def deduplicate(
        self,
        response: SearchResponse,
    ) -> SearchResponse:

        unique: Dict[str, SearchResult] = {}

        for result in response.results:

            key = (
                result.source.duplicate_id
                or result.source.url.strip().lower()
            )

            if key not in unique:
                unique[key] = result
                continue

            existing = unique[key]

            existing.source.merge(result.source)

            if result.source.score > existing.source.score:
                unique[key] = result

        response.results = list(unique.values())
        response.sort()

        return response


deduplicator = BrowserDeduplicator()
