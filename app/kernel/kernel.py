"""
Vikram AI Kernel
"""
from __future__ import annotations

from app.capabilities.chat.capability import ChatCapability
from app.kernel.executor import Executor
from app.kernel.models.result import Result
from app.kernel.models.task import Task
from app.kernel.pipeline.context_builder import builder
from app.kernel.pipeline.middleware import middleware
from app.kernel.registry import CapabilityRegistry
from app.kernel.scheduler import Scheduler


class AIKernel:

    def __init__(self):

        self.registry = CapabilityRegistry()

        self.scheduler = Scheduler()

        self.executor = Executor(self.registry)

        self._register_builtin_capabilities()

    def _register_builtin_capabilities(self):

        self.registry.register(ChatCapability())

    async def execute(self, task: Task) -> Result:

        await self.scheduler.submit(task)

        next_task = await self.scheduler.next_task()

        if next_task is None:
            return Result.fail(error="Scheduler returned no task.")

        context = builder.build(
            next_task,
            self.registry,
        )

        next_task = await middleware.before(
            next_task,
            context,
        )

        result = await self.executor.execute(
            next_task,
            context,
        )

        result = await middleware.after(
            next_task,
            result,
            context,
        )

        return result

    async def initialize(self):

        await self.registry.initialize()

    async def shutdown(self):

        await self.registry.shutdown()

    def capabilities(self):

        return self.registry.names()

    async def health(self):

        return {
            "status":"healthy",
            "capabilities":self.capabilities(),
            "queue":await self.scheduler.size(),
        }


kernel = AIKernel()
