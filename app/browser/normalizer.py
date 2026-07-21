"""
Browser Response Normalizer
"""
from __future__ import annotations

from typing import Any, Callable, Dict

from app.browser.models.search_result import SearchResponse


class BrowserNormalizer:

    def __init__(self) -> None:
        self._handlers: Dict[str, Callable[..., SearchResponse]] = {}

    def register(
        self,
        provider: str,
        handler: Callable[..., SearchResponse],
    ) -> None:
        self._handlers[provider.lower()] = handler

    def unregister(
        self,
        provider: str,
    ) -> None:
        self._handlers.pop(provider.lower(), None)

    def supports(
        self,
        provider: str,
    ) -> bool:
        return provider.lower() in self._handlers

    def providers(self) -> list[str]:
        return sorted(self._handlers.keys())

    def normalize(
        self,
        provider: str,
        query: str,
        payload: Any,
    ) -> SearchResponse:

        provider = provider.lower()

        handler = self._handlers.get(provider)

        if handler is None:
            raise ValueError(
                f"No normalizer registered for '{provider}'"
            )

        response = handler(
            query=query,
            payload=payload,
        )

        if not response.metadata.provider:
            response.metadata.provider = provider

        if not response.metadata.query:
            response.metadata.query = query

        response.unique()
        response.sort()

        return response


normalizer = BrowserNormalizer()
