"""
Vikram AI Result Model
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict


@dataclass
class Result:
    """
    Standard execution result returned by the AI Kernel.
    """

    success: bool = True

    output: Any = None

    error: str | None = None

    metadata: Dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    created_at: datetime = field(default_factory=datetime.utcnow)

    duration_ms: float = 0.0

    capability: str = ""

    task_id: str = ""

    @classmethod
    def ok(
        cls,
        output: Any = None,
        **kwargs,
    ):
        return cls(
            success=True,
            output=output,
            **kwargs,
        )

    @classmethod
    def fail(
        cls,
        error: str,
        **kwargs,
    ):
        return cls(
            success=False,
            error=error,
            **kwargs,
        )

    def to_dict(self):
        return {
            "success": self.success,
            "output": self.output,
            "error": self.error,
            "metadata": self.metadata,
            "capability": self.capability,
            "task_id": self.task_id,
            "duration_ms": self.duration_ms,
            "created_at": self.created_at.isoformat(),
        }

    def __bool__(self):
        return self.success

    def __repr__(self):
        return (
            f"<Result "
            f"success={self.success} "
            f"capability={self.capability}>"
        )
