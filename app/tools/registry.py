"""
Tool Registry
"""

from __future__ import annotations


class ToolRegistry:

    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool["name"]] = tool

    def get(self, name):
        return self._tools.get(name)

    def exists(self, name):
        return name in self._tools

    def list(self):
        return list(self._tools.values())

    def names(self):
        return list(self._tools.keys())

    def count(self):
        return len(self._tools)


tool_registry = ToolRegistry()

tool_registry.register(
    {
        "name": "calculator",
        "description": "Solve mathematical expressions.",
        "category": "utility",
    }
)

tool_registry.register(
    {
        "name": "time",
        "description": "Current date and time.",
        "category": "utility",
    }
)

tool_registry.register(
    {
        "name": "web_search",
        "description": "Search the web.",
        "category": "browser",
    }
)
