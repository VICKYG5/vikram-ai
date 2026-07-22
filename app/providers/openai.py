from openai import AsyncOpenAI

from app.config import get_settings
from app.providers.base import BaseLLMProvider
from app.providers.models.response import ProviderResponse
from app.providers.utils import MessageNormalizer


class OpenAIProvider(BaseLLMProvider):

    def __init__(self):
        super().__init__("openai")

        settings = get_settings()

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key
        )

        self.model = settings.openai_model

    async def chat(self, messages: list, **kwargs):

        normalized = MessageNormalizer.normalize(messages)

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=normalized,
        )

        text = response.choices[0].message.content or ""

        return ProviderResponse(
            text=text.strip()
        )

    async def health(self):
        return {
            "provider": self.name,
            "status": "healthy",
        }
