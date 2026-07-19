"""
Vikram AI Execution Engine
"""

from __future__ import annotations

import time

from app.kernel.models.result import Result
from app.kernel.models.task import Task
from app.kernel.registry import CapabilityRegistry


class Executor:
    """
    Executes tasks using registered capabilities.
    """

    def __init__(self, registry: CapabilityRegistry):
        self.registry = registry

    async def execute(self, task: Task) -> Result:
        start = time.perf_counter()

        capability = await self.registry.find_handler(task)

        if capability is None:
            return Result.fail(
                error="No capability available for task.",
                task_id=task.id,
            )

        try:
            task.start()

            output = await capability.execute(task, {})

            task.complete(output)

            elapsed = (time.perf_counter() - start) * 1000

            return Result.ok(
                output=output,
                capability=capability.name,
                task_id=task.id,
                duration_ms=elapsed,
            )

        except Exception as exc:
            task.fail(exc)

            elapsed = (time.perf_counter() - start) * 1000

            return Result.fail(
                error=str(exc),
                capability=capability.name,
                task_id=task.id,
                duration_ms=elapsed,
            )
