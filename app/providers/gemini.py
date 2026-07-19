from google import genai
from app.config import get_settings
from app.providers.base import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):

    def __init__(self):
        super().__init__("gemini")

        settings = get_settings()

        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

        self.model = settings.gemini_model

    async def chat(self, messages: list, **kwargs):

        if not messages:
            return "No message received."

        prompt = ""

        for msg in messages:
            role = msg.get("role", "user").upper()
            content = msg.get("content", "")

            prompt += f"{role}:\n{content}\n\n"

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return response.text.strip()

    async def health(self):
        return {
            "provider": self.name,
            "status": "healthy",
        }
