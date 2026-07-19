"""
Vikram AI Capability Interface
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Capability(ABC):
    """
    Base interface for every AI capability.

    Every capability (chat, browser, filesystem, coding, memory, etc.)
    must inherit from this class.
    """

    name: str = "unknown"
    description: str = ""

    @abstractmethod
    async def can_handle(self, task: Any) -> bool:
        """
        Return True if this capability can execute the task.
        """
        raise NotImplementedError

    @abstractmethod
    async def execute(self, task: Any, context: Any) -> Any:
        """
        Execute the task.
        """
        raise NotImplementedError

    async def initialize(self) -> None:
        """
        Optional startup hook.
        """
        return None

    async def shutdown(self) -> None:
        """
        Optional shutdown hook.
        """
        return None

    def info(self) -> dict:
        return {
            "name": self.name,
            "description": self.description,
        }

    def __repr__(self) -> str:
        return f"<Capability {self.name}>"
