"""
Tool Result
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ToolResult:
    success: bool
    tool: str
    output: Any = None
    error: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def ok(cls, tool: str, output=None, metadata=None):
        return cls(
            success=True,
            tool=tool,
            output=output,
            metadata=metadata or {},
        )

    @classmethod
    def fail(cls, tool: str, error: str):
        return cls(
            success=False,
            tool=tool,
            error=error,
        )
