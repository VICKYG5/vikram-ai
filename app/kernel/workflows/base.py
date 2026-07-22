"""
Workflow Base
"""
from __future__ import annotations

from abc import ABC, abstractmethod


class Workflow(ABC):

    name = "workflow"

    async def before(
        self,
        task,
        context,
    ):
        return task, context

    @abstractmethod
    async def run(
        self,
        task,
        context,
    ):
        raise NotImplementedError

    async def after(
        self,
        task,
        result,
        context,
    ):
        return result
