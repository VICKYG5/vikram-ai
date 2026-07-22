"""
Tool Manager
"""

from app.plugins.manager import plugin_manager
from app.tools.models import ToolResult
from app.tools.registry import tool_registry


class ToolManager:
    def available(self):
        return tool_registry.list()

    def schemas(self):
        return tool_registry.export_schema()

    def names(self):
        return tool_registry.names()

    def exists(self, name):
        return tool_registry.exists(name)

    async def execute(self, name, **kwargs):
        plugin = plugin_manager.get(name)

        if plugin is None:
            return ToolResult.fail(
                tool=name,
                error=f"Unknown tool: {name}",
            )

        try:
            result = await plugin.run(**kwargs)

            return ToolResult.ok(
                tool=name,
                output=result,
                metadata={
                    "arguments": kwargs,
                },
            )

        except Exception as exc:
            return ToolResult.fail(
                tool=name,
                error=str(exc),
            )


tool_manager = ToolManager()
