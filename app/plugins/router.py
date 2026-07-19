from app.plugins.registry import plugin_manager


class PluginRouter:

    async def handle(self, prompt: str):

        text = prompt.lower().strip()

        # Web Search (highest priority)
        search_words = [
            "search",
            "latest",
            "news",
            "weather",
            "forecast",
            "look up",
            "find",
            "internet",
            "web",
            "google",
        ]

        if any(word in text for word in search_words):
            return await plugin_manager.get("web_search").run(query=prompt)

        # Calculator
        if any(op in text for op in ["+", "-", "*", "/", "(", ")"]):
            return await plugin_manager.get("calculator").run(expression=prompt)

        # Time
        if any(word in text for word in ["time", "date", "clock", "today"]):
            return await plugin_manager.get("time").run()

        return None


plugin_router = PluginRouter()
