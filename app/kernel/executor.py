"""
Vikram AI Execution Engine
"""

from __future__ import annotations

import time

from app.kernel.models.result import Result
from app.kernel.registry import CapabilityRegistry


class Executor:

    def __init__(self, registry: CapabilityRegistry):
        self.registry = registry

    async def execute(self, task, context=None):

        context = context or {}

        start = time.perf_counter()

        capability = await self.registry.find_handler(task)

        if capability is None:
            return Result.fail(
                error="No capability available.",
                task_id=task.id,
            )

        try:

            task.start()

            result = await capability.execute(task, context)

            task.complete(result.output)

            result.duration_ms = (time.perf_counter() - start) * 1000

            return result

        except Exception as exc:

            task.fail(exc)

            return Result.fail(
                error=str(exc),
                capability=getattr(capability, "name", ""),
                task_id=task.id,
                duration_ms=(time.perf_counter() - start) * 1000,
            )
