"""
Browser Ranking Engine
"""
from __future__ import annotations

from app.browser.models.search_result import SearchResponse


class BrowserRankingEngine:
    """
    Computes ranking scores for normalized search results.
    """

    PROVIDER_WEIGHTS = {
        "serper": 1.00,
        "duckduckgo": 0.90,
    }

    def rank(
        self,
        response: SearchResponse,
    ) -> SearchResponse:

        total = len(response.results)

        if total == 0:
            return response

        for index, result in enumerate(response.results):
            provider = (result.provider or "").lower()

            provider_weight = self.PROVIDER_WEIGHTS.get(
                provider,
                0.80,
            )

            position_score = 1.0 - (index / total)

            provider_score = (
                result.source.provider_score
                * provider_weight
            )

            confidence = result.source.confidence

            result.source.score = (
                position_score * 0.40
                + provider_score * 0.40
                + confidence * 0.20
            )

        response.sort()
        return response


ranking_engine = BrowserRankingEngine()
