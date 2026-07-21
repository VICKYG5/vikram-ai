"""
Browser Provider Failover
"""
from __future__ import annotations

import asyncio
from typing import Any


class BrowserFailover:
    """
    Executes browser providers in parallel.
    Returns all successful responses.
    """

    def __init__(self) -> None:
        self._providers: list[Any] = []

    def register(self, provider: Any) -> None:
        if provider not in self._providers:
            self._providers.append(provider)

    def unregister(self, provider: Any) -> None:
        if provider in self._providers:
            self._providers.remove(provider)

    def clear(self) -> None:
        self._providers.clear()

    def providers(self) -> list[Any]:
        return list(self._providers)

    async def search(self, query: str, **kwargs):
        if not self._providers:
            raise RuntimeError("No browser provider available.")

        tasks = [
            provider.search(query=query, **kwargs)
            for provider in self._providers
        ]

        responses = await asyncio.gather(
            *tasks,
            return_exceptions=True,
        )

        results = []
        errors = []

        for response in responses:
            if isinstance(response, Exception):
                errors.append(response)
            elif response is not None:
                results.append(response)

        if results:
            return results

        if errors:
            raise errors[0]

        raise RuntimeError("No browser provider returned results.")


browser_failover = BrowserFailover()
