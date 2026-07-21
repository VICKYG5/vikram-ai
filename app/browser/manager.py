"""
Browser Manager
"""
from __future__ import annotations

from app.browser.aggregator import aggregator
from app.browser.cache import browser_cache
from app.browser.deduplicator import deduplicator
from app.browser.failover import browser_failover
from app.browser.normalizer import normalizer
from app.browser.ranking import ranking_engine
from app.browser.providers import browser_registry


class BrowserManager:
    """
    Main browser orchestration layer.
    """

    def __init__(self) -> None:
        self.cache = browser_cache
        self.normalizer = normalizer
        self.deduplicator = deduplicator
        self.ranking = ranking_engine
        self.aggregator = aggregator
        self.failover = browser_failover

        for provider in browser_registry.all():
            self.failover.register(provider)

    async def search(
        self,
        query: str,
        use_cache: bool = True,
        **kwargs,
    ):
        cache_key = query.strip().lower()

        if use_cache:
            cached = self.cache.get(cache_key)
            if cached is not None:
                return cached

        responses = await self.failover.search(
            query=query,
            **kwargs,
        )

        response = self.aggregator.aggregate(responses)
        response = self.deduplicator.deduplicate(response)
        response = self.ranking.rank(response)

        if use_cache:
            self.cache.put(cache_key, response)

        return response

    def register_provider(self, provider) -> None:
        self.failover.register(provider)

    def unregister_provider(self, provider) -> None:
        self.failover.unregister(provider)

    def clear_cache(self) -> None:
        self.cache.clear()


browser_manager = BrowserManager()
