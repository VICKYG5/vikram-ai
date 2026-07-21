"""
Kernel Result
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Result:

    success: bool
    output: object = None
    error: str | None = None
    capability: str = ""
    task_id: str = ""
    duration_ms: float = 0.0

    @classmethod
    def ok(
        cls,
        output=None,
        capability="",
        task_id="",
    ):
        return cls(
            success=True,
            output=output,
            capability=capability,
            task_id=task_id,
        )

    @classmethod
    def fail(
        cls,
        error="",
        capability="",
        task_id="",
        duration_ms=0.0,
    ):
        return cls(
            success=False,
            error=error,
            capability=capability,
            task_id=task_id,
            duration_ms=duration_ms,
        )
