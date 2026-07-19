from app.plugins.registry import plugin_manager
from app.core.logger import log_tool

class ToolExecutor:

    async def execute(self, tool, prompt):

        log_tool(tool, prompt)

        if tool == "calculator":
            return await plugin_manager.get("calculator").run(expression=prompt)

        if tool == "time":
            return await plugin_manager.get("time").run()

        if tool == "web_search":
            return await plugin_manager.get("web_search").run(query=prompt)

        return None

tool_executor = ToolExecutor()
