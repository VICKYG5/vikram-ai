from app.providers import AIProvider


class AIRouter:
    def __init__(self):
        self.providers: dict[str, AIProvider] = {}

    def register(self, name: str, provider: AIProvider):
        self.providers[name] = provider

    async def chat(self, provider_name: str, message: str) -> str:
        provider = self.providers.get(provider_name)

        if provider is None:
            raise ValueError(f"Provider '{provider_name}' not found.")

        return await provider.chat(message)
