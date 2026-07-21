"""
Browser Provider Base Interface
"""
from __future__ import annotations

from abc import ABC, abstractmethod

from app.browser.models.search_result import SearchResponse


class BrowserProvider(ABC):

    name: str = "base"
    priority: int = 100
    enabled: bool = True
    timeout: int = 20

    @abstractmethod
    async def search(
        self,
        query: str,
        **kwargs,
    ) -> SearchResponse:
        raise NotImplementedError

    async def health(self) -> bool:
        return True

    async def initialize(self) -> None:
        pass

    async def shutdown(self) -> None:
        pass

    @property
    def weight(self) -> float:
        return 1.0

    def supports(self, query: str) -> bool:
        return self.enabled

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(name={self.name!r}, priority={self.priority}, enabled={self.enabled})"
        )
