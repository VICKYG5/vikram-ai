"""
Provider Router
"""

from app.providers.registry import provider_manager


class ProviderRouter:
    async def chat(self, messages, **kwargs):
        provider = provider_manager.get_active()
        return await provider.chat(messages, **kwargs)

    async def generate(self, messages, tools=None, **kwargs):
        provider = provider_manager.get_active()
        return await provider.generate(
            messages,
            tools=tools,
            **kwargs,
        )

    def active(self):
        return provider_manager.get_active()

    def status(self):
        return provider_manager.status()


provider_router = ProviderRouter()
