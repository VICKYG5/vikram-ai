"""
Tool Registry
"""

from __future__ import annotations

from app.providers.models import ToolParameter, ToolSchema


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

    def export_schema(self):
        schemas = []

        for tool in self._tools.values():
            parameters = []

            for parameter in tool.get("parameters", []):
                parameters.append(
                    ToolParameter(
                        name=parameter["name"],
                        type=parameter.get("type", "string"),
                        description=parameter.get("description", ""),
                        required=parameter.get("required", False),
                    )
                )

            schemas.append(
                ToolSchema(
                    name=tool["name"],
                    description=tool.get("description", ""),
                    parameters=parameters,
                )
            )

        return schemas


tool_registry = ToolRegistry()

tool_registry.register(
    {
        "name": "calculator",
        "description": "Evaluate a mathematical expression.",
        "category": "utility",
        "parameters": [
            {
                "name": "expression",
                "type": "string",
                "description": "Mathematical expression to evaluate.",
                "required": True,
            }
        ],
    }
)

tool_registry.register(
    {
        "name": "time",
        "description": "Return the current date and time.",
        "category": "utility",
        "parameters": [],
    }
)

tool_registry.register(
    {
        "name": "web_search",
        "description": "Search the web for current information.",
        "category": "browser",
        "parameters": [
            {
                "name": "query",
                "type": "string",
                "description": "Search query.",
                "required": True,
            }
        ],
    }
)
