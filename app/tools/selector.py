from app.tools.manager import tool_manager


class PluginRouter:

    async def handle(self, prompt: str):
        text = prompt.lower().strip()

        # Web Search
        if any(word in text for word in (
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
        )):
            return await tool_manager.execute(
                "web_search",
                query=prompt,
            )

        # Calculator
        if any(op in text for op in ("+", "-", "*", "/", "(", ")")):
            return await tool_manager.execute(
                "calculator",
                expression=prompt,
            )

        # Time
        if any(word in text for word in (
            "time",
            "date",
            "clock",
            "today",
        )):
            return await tool_manager.execute("time")

        return None


plugin_router = PluginRouter()
