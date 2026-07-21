"""
Browser Response Normalizer

Converts provider-specific search results into the internal
SearchResponse model.
"""

from __future__ import annotations

from typing import Any

from app.browser.models.search_result import SearchResponse


class BrowserNormalizer:
    """
    Base browser response normalizer.
    """

    def normalize(
        self,
        provider: str,
        query: str,
        payload: Any,
    ) -> SearchResponse:
        raise NotImplementedError

from typing import Dict, Callable

from app.browser.models.search_result import (
    SearchMetadata,
    SearchResponse,
)


class BrowserNormalizer:
    """
    Provider-independent response normalizer.
    """

    def __init__(self) -> None:
        self._handlers: Dict[str, Callable] = {}

    def register(
        self,
        provider: str,
        handler: Callable,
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
        payload,
    ) -> SearchResponse:
        provider = provider.lower()

        if provider not in self._handlers:
            raise ValueError(
                f"No normalizer registered for '{provider}'"
            )

        response = self._handlers[provider](
            query=query,
            payload=payload,
        )

        if response.metadata.provider == "":
            response.metadata.provider = provider

        if response.metadata.query == "":
            response.metadata.query = query

        response.sort()
        response.unique()

        return response


normalizer = BrowserNormalizer()

