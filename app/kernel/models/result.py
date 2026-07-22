"""
Kernel Result
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Result:
    success: bool

    output: Any = None
    error: str | None = None

    capability: str = ""
    task_id: str = ""

    duration_ms: float = 0.0

    metadata: dict[str, Any] = field(default_factory=dict)
    steps: list[dict[str, Any]] = field(default_factory=list)

    @classmethod
    def ok(
        cls,
        output=None,
        capability="",
        task_id="",
        metadata=None,
        steps=None,
    ):
        return cls(
            success=True,
            output=output,
            capability=capability,
            task_id=task_id,
            metadata=metadata or {},
            steps=steps or [],
        )

    @classmethod
    def fail(
        cls,
        error="",
        capability="",
        task_id="",
        duration_ms=0.0,
        metadata=None,
    ):
        return cls(
            success=False,
            error=error,
            capability=capability,
            task_id=task_id,
            duration_ms=duration_ms,
            metadata=metadata or {},
        )
