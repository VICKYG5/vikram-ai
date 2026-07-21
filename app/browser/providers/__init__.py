from app.browser.providers.base import BrowserProvider
from app.browser.providers.duckduckgo import DuckDuckGoProvider
from app.browser.providers.registry import (
    BrowserProviderRegistry,
    browser_registry,
)
from app.browser.providers.serper import SerperProvider

browser_registry.register(SerperProvider())
browser_registry.register(DuckDuckGoProvider())

__all__ = [
    "BrowserProvider",
    "BrowserProviderRegistry",
    "DuckDuckGoProvider",
    "SerperProvider",
    "browser_registry",
]
