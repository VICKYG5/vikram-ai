"""
Tool Registry
"""

class ToolRegistry:

    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.name] = tool

    def unregister(self, name):
        self._tools.pop(name, None)

    def get(self, name):
        return self._tools.get(name)

    def names(self):
        return sorted(self._tools.keys())

    def statistics(self):
        return {
            "count": len(self._tools),
            "tools": self.names(),
        }


tool_registry = ToolRegistry()
