"""
Tool Base
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Tool(ABC):

    name = "tool"

    @abstractmethod
    async def execute(self, **kwargs):
        raise NotImplementedError
