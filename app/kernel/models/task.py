"""
Vikram AI Task Model
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict
from uuid import uuid4


class TaskPriority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """
    Represents one executable AI task.
    """

    prompt: str

    priority: TaskPriority = TaskPriority.NORMAL

    metadata: Dict[str, Any] = field(default_factory=dict)

    id: str = field(default_factory=lambda: str(uuid4()))

    status: TaskStatus = TaskStatus.PENDING

    created_at: datetime = field(default_factory=datetime.utcnow)

    updated_at: datetime = field(default_factory=datetime.utcnow)

    result: Any = None

    error: str | None = None

    def start(self):
        self.status = TaskStatus.RUNNING
        self.updated_at = datetime.utcnow()

    def complete(self, result: Any):
        self.status = TaskStatus.COMPLETED
        self.result = result
        self.updated_at = datetime.utcnow()

    def fail(self, error: Exception | str):
        self.status = TaskStatus.FAILED
        self.error = str(error)
        self.updated_at = datetime.utcnow()

    def cancel(self):
        self.status = TaskStatus.CANCELLED
        self.updated_at = datetime.utcnow()

    @property
    def finished(self) -> bool:
        return self.status in (
            TaskStatus.COMPLETED,
            TaskStatus.FAILED,
            TaskStatus.CANCELLED,
        )

    def to_dict(self):
        return {
            "id": self.id,
            "prompt": self.prompt,
            "priority": self.priority.value,
            "status": self.status.value,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "error": self.error,
        }

    def __repr__(self):
        return (
            f"<Task "
            f"id={self.id[:8]} "
            f"status={self.status.value} "
            f"priority={self.priority.value}>"
        )
