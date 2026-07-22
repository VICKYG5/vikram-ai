"""
Tool Call Model
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ToolCall:
    tool: str
    arguments: dict[str, Any] = field(default_factory=dict)
    confidence: float = 1.0

    @property
    def valid(self) -> bool:
        return bool(self.tool)

    @classmethod
    def none(cls):
        return cls(tool="")
