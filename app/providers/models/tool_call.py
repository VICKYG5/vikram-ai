"""
Provider Tool Call
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ToolCall:
    name: str
    arguments: dict[str, Any] = field(default_factory=dict)
    id: str = ""
    type: str = "function"

    @property
    def valid(self) -> bool:
        return bool(self.name)

    @classmethod
    def empty(cls):
        return cls(name="")
