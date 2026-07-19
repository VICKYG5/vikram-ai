from app.providers.base import BaseLLMProvider


class DummyProvider(BaseLLMProvider):
    def __init__(self):
        super().__init__("dummy")

    async def chat(self, messages, **kwargs):
        if not messages:
            return "No message received."

        last = messages[-1].get("content", "")
        return f"Dummy AI Response: {last}"

    async def health(self):
        return {"status": "healthy", "provider": self.name}
