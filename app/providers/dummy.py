"""
Dummy Provider
"""

from app.providers.models.response import ProviderResponse


class DummyProvider:
    name = "dummy"

    async def chat(self, messages):
        if isinstance(messages, list) and messages:
            last = messages[-1]
            if isinstance(last, dict):
                prompt = last.get("content", "")
            else:
                prompt = str(last)
        else:
            prompt = str(messages)

        return ProviderResponse(
            text=f"Dummy AI Response: {prompt}"
        )
