"""
Tool Call Model
"""

from dataclasses import dataclass, field


@dataclass
class ToolCall:
    tool: str
    arguments: dict = field(default_factory=dict)
    confidence: float = 1.0

    def valid(self):
        return bool(self.tool)

    @classmethod
    def none(cls):
        return cls(tool="")
