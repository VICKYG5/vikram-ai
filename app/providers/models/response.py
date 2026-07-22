"""
Provider Response
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from app.providers.models.tool_call import ToolCall
from app.providers.models.usage import Usage


@dataclass(slots=True)
class ProviderResponse:
    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    usage: Usage = field(default_factory=Usage.empty)
    finish_reason: str = "stop"
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def has_tool_calls(self) -> bool:
        return len(self.tool_calls) > 0

    @property
    def first_tool_call(self) -> ToolCall | None:
        if self.tool_calls:
            return self.tool_calls[0]
        return None

    @classmethod
    def text_response(cls, text: str):
        return cls(text=text)

    @classmethod
    def tool_response(cls, tool_calls: list[ToolCall]):
        return cls(tool_calls=tool_calls)
