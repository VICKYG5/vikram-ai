"""
Search Provider Manager
"""

from __future__ import annotations

from app.capabilities.browser.providers.duckduckgo import DuckDuckGoProvider


class SearchProviderManager:
    def __init__(self):
        self.providers = {}
        self.active = None

    def register(self, provider):
        self.providers[provider.name] = provider

    def set_active(self, name: str):
        if name not in self.providers:
            raise ValueError(f"Unknown provider: {name}")
        self.active = self.providers[name]

    def get(self):
        if self.active is None:
            raise RuntimeError("No active search provider")
        return self.active


provider_manager = SearchProviderManager()
provider_manager.register(DuckDuckGoProvider())
provider_manager.set_active("duckduckgo")
