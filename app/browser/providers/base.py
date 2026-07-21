"""
Browser Provider Base Interface
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.browser.models.search_result import SearchResponse


class BrowserProvider(ABC):
    """
    Base interface for all browser search providers.
    """

    name: str = "base"
    priority: int = 100
    enabled: bool = True

    @abstractmethod
    async def search(
        self,
        query: str,
        **kwargs,
    ) -> SearchResponse:
        """
        Execute a search and return normalized results.
        """
        raise NotImplementedError

    async def health(self) -> bool:
        """
        Provider health check.
        """
        return True

    async def initialize(self) -> None:
        """
        Optional initialization hook.
        """
        return None

    async def shutdown(self) -> None:
        """
        Optional cleanup hook.
        """
        return None

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(name={self.name!r}, priority={self.priority})"
        )
