"""
Browser Provider Registry
"""

from __future__ import annotations

from app.browser.providers.base import BrowserProvider


class BrowserProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[str, BrowserProvider] = {}

    def register(self, provider: BrowserProvider) -> None:
        self._providers[provider.name] = provider

    def unregister(self, name: str) -> None:
        self._providers.pop(name, None)

    def get(self, name: str) -> BrowserProvider:
        if name not in self._providers:
            raise KeyError(f"Unknown provider: {name}")
        return self._providers[name]

    def all(self) -> list[BrowserProvider]:
        return sorted(
            self._providers.values(),
            key=lambda p: p.priority,
        )

    def names(self) -> list[str]:
        return sorted(self._providers.keys())

    def clear(self) -> None:
        self._providers.clear()

    def __contains__(self, name: str) -> bool:
        return name in self._providers

    def __len__(self) -> int:
        return len(self._providers)


browser_registry = BrowserProviderRegistry()
