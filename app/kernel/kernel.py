"""
Vikram AI Kernel
"""

from __future__ import annotations

from app.capabilities.browser.capability import BrowserCapability
from app.capabilities.chat.capability import ChatCapability
from app.capabilities.coding.capability import CodingCapability
from app.capabilities.terminal.capability import TerminalCapability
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
        self.registry.register(TerminalCapability())
        self.registry.register(BrowserCapability())
        self.registry.register(CodingCapability())

    async def execute(self, task: Task) -> Result:

        await self.scheduler.submit(task)

        task = await self.scheduler.next_task()

        if task is None:
            return Result.fail(error="Scheduler returned no task.")

        context = builder.build(task, self.registry)

        task = await middleware.before(task, context)

        result = await self.executor.execute(task, context)

        result = await middleware.after(task, result, context)

        return result

    async def initialize(self):
        await self.registry.initialize()

    async def shutdown(self):
        await self.registry.shutdown()

    def capabilities(self):
        return self.registry.names()

    async def health(self):
        return {
            "status": "healthy",
            "capabilities": self.capabilities(),
            "queue": await self.scheduler.size(),
        }


kernel = AIKernel()
