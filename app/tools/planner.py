from app.providers.registry import provider_manager
from app.tools.registry import TOOLS

SYSTEM_PROMPT = """
You are a tool planner.

Available tools:

calculator
time
web_search

Return ONLY one word.

calculator
time
web_search
none
"""

class ToolPlanner:

    async def decide(self, prompt: str):

        provider = provider_manager.get_active()

        result = await provider.chat([
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":prompt
            }
        ])

        return result.strip().lower()

tool_planner = ToolPlanner()
