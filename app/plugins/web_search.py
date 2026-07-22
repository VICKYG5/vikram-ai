import os

import requests
from dotenv import load_dotenv

from app.plugins.base import BasePlugin
from app.providers.registry import provider_manager

load_dotenv(dotenv_path=".env")


class WebSearchPlugin(BasePlugin):
    name = "web_search"

    async def run(self, query: str):
        key = os.getenv("SERPER_API_KEY")

        if not key:
            return "SERPER_API_KEY not configured."

        response = requests.post(
            "https://google.serper.dev/search",
            headers={
                "X-API-KEY": key,
                "Content-Type": "application/json",
            },
            json={"q": query},
            timeout=20,
        )

        data = response.json()
        organic = data.get("organic", [])

        if not organic:
            return "No search results."

        text = ""

        for index, item in enumerate(organic[:5], start=1):
            text += (
                f"Result {index}\n"
                f"Title: {item.get('title','')}\n"
                f"Snippet: {item.get('snippet','')}\n"
                f"Link: {item.get('link','')}\n\n"
            )

        provider = provider_manager.get_active()

        result = await provider.chat(
            [
                {
                    "role": "system",
                    "content": (
                        "Summarize these web search results. "
                        "Mention important sources."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Question:\n{query}\n\n{text}",
                },
            ]
        )

        return result.text
