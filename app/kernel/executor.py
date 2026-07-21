"""
Vikram AI Execution Engine
"""

from __future__ import annotations

import time

from app.agents.orchestrator import orchestrator
from app.kernel.models.result import Result
from app.kernel.registry import CapabilityRegistry


class Executor:

    def __init__(self, registry: CapabilityRegistry):
        self.registry = registry

    async def execute(self, task, context=None):

        context = context or {}

        start = time.perf_counter()

        try:

            task.start()

            result = await orchestrator.execute(task, context)

            task.complete(result.output)

            result.duration_ms = (
                time.perf_counter() - start
            ) * 1000

            return result

        except Exception as exc:

            task.fail(exc)

            return Result.fail(
                error=str(exc),
                task_id=str(task.id),
                duration_ms=(
                    time.perf_counter() - start
                ) * 1000,
            )
