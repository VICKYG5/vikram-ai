"""
Kernel Tool Registry
"""

from app.tools.registry import tool_registry as core_tool_registry


class KernelToolRegistry:

    def list(self):
        return core_tool_registry.list()

    def names(self):
        return core_tool_registry.names()

    def count(self):
        return core_tool_registry.count()

    def schemas(self):
        return core_tool_registry.export_schema()

    def statistics(self):
        return {
            "count": self.count(),
            "tools": self.names(),
        }


tool_registry = KernelToolRegistry()
