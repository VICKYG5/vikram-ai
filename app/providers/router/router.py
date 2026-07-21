"""
Provider Router
"""

from app.providers.registry import provider_manager


class ProviderRouter:

    async def generate(self, messages):

        provider = provider_manager.get_active()

        return await provider.chat(messages)

    def active(self):
        return provider_manager.get_active()

    def status(self):
        return provider_manager.status()


provider_router = ProviderRouter()
