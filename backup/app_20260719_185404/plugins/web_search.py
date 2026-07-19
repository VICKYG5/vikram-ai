import os
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

from app.plugins.base import BasePlugin
from app.providers.registry import provider_manager


class WebSearchPlugin(BasePlugin):

    name = "web_search"

    async def run(self, query: str):

        key = os.getenv("SERPER_API_KEY")

        if not key:
            return "SERPER_API_KEY not configured."

        r = requests.post(
            "https://google.serper.dev/search",
            headers={
                "X-API-KEY": key,
                "Content-Type": "application/json",
            },
            json={"q": query},
            timeout=20,
        )

        data = r.json()

        organic = data.get("organic", [])

        if not organic:
            return "No search results."

        text = ""

        for i, item in enumerate(organic[:5], 1):
            text += f"""
Result {i}
Title: {item.get('title','')}
Snippet: {item.get('snippet','')}
Link: {item.get('link','')}

"""

        provider = provider_manager.get_active()

        return await provider.chat([
            {
                "role": "system",
                "content": "Summarize these web search results and mention sources at the end."
            },
            {
                "role": "user",
                "content": f"Question: {query}\n\n{text}"
            }
        ])
