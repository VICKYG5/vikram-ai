"""
Workflow Base
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Workflow(ABC):

    name = "workflow"

    @abstractmethod
    async def run(self, task, context):
        raise NotImplementedError
