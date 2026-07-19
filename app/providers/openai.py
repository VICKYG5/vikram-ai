from openai import AsyncOpenAI

from app.config import get_settings
from app.providers.base import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):
    def __init__(self):
        super().__init__("openai")

        settings = get_settings()

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key
        )

        self.model = settings.openai_model

    async def chat(self, messages: list, **kwargs):
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )

        return response.choices[0].message.content

    async def health(self):
        return {
            "provider": self.name,
            "status": "healthy",
        }
