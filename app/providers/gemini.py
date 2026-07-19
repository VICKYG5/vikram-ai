from google import genai

from app.config import get_settings
from app.providers.base import AIProvider


class GeminiProvider(AIProvider):
    def __init__(self):
        settings = get_settings()

        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

        # Latest stable model
        self.model = "gemini-3.5-flash"

    async def chat(self, message: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=message,
        )

        return response.text
