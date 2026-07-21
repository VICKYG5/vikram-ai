"""
Browser Aggregator
"""

from __future__ import annotations

from typing import Iterable

from app.browser.models.search_result import SearchResponse


class BrowserAggregator:
    """
    Aggregates multiple SearchResponse objects into one.
    """

    def aggregate(
        self,
        responses: Iterable[SearchResponse],
    ) -> SearchResponse:

        responses = list(responses)

        if not responses:
            raise ValueError("No search responses supplied.")

        merged = responses[0].clone()

        for response in responses[1:]:
            merged.merge(response)

        merged.unique()
        merged.sort()

        return merged


aggregator = BrowserAggregator()

