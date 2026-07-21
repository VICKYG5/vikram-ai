"""
Tool Manager
"""

from app.kernel.tools.registry import tool_registry


class ToolManager:

    async def execute(self, name, **kwargs):

        tool = tool_registry.get(name)

        if tool is None:
            return None

        return await tool.execute(**kwargs)


tool_manager = ToolManager()
