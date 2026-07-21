"""
Browser Client
"""

from app.capabilities.browser.providers import provider_manager


class BrowserClient:
    async def search(self, query: str):
        provider = provider_manager.get()
        response = await provider.search(query)
        return response.to_dict()


browser_client = BrowserClient()
