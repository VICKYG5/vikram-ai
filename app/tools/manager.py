"""
Tool Manager
"""

from app.plugins.manager import plugin_manager
from app.tools.registry import tool_registry


class ToolManager:

    def available(self):
        return tool_registry.list()

    def names(self):
        return tool_registry.names()

    def exists(self, name):
        return tool_registry.exists(name)

    async def execute(self, name, **kwargs):
        plugin = plugin_manager.get(name)

        if plugin is None:
            raise ValueError(f"Unknown tool: {name}")

        return await plugin.run(**kwargs)


tool_manager = ToolManager()
