"""
Kernel Executor
"""
from __future__ import annotations

import time

from app.kernel.models.result import Result
from app.kernel.workflows.manager import workflow_manager


class Executor:

    def __init__(self, registry):
        self.registry = registry

    async def execute(
        self,
        task,
        context=None,
    ):
        context = context or {}

        start = time.perf_counter()

        try:
            task.start()

            result = await workflow_manager.execute(
                task,
                context,
            )

            if hasattr(context, "save_result"):
                capability = task.metadata.get(
                    "capability",
                    "unknown",
                )
                context.save_result(
                    capability,
                    result,
                )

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
