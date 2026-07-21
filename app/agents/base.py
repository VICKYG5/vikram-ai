"""
Base Agent
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Agent(ABC):

    name = "agent"

    @abstractmethod
    async def run(self, task, context):
        raise NotImplementedError
