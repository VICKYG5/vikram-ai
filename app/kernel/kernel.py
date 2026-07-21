"""
Vikram AI Kernel
"""

from __future__ import annotations

from app.capabilities.browser.capability import BrowserCapability
from app.capabilities.chat.capability import ChatCapability
from app.capabilities.coding.capability import CodingCapability
from app.capabilities.terminal.capability import TerminalCapability
from app.kernel.executor import Executor
from app.kernel.health import health
from app.kernel.models.result import Result
from app.kernel.pipeline.context_builder import builder
from app.kernel.pipeline.middleware import middleware
from app.kernel.registry import CapabilityRegistry
from app.kernel.scheduler import Scheduler


class AIKernel:

    def __init__(self):

        self.registry = CapabilityRegistry()

        self.scheduler = Scheduler()

        self.executor = Executor(self.registry)

        self._register()

    def _register(self):

        self.registry.register(ChatCapability())
        self.registry.register(TerminalCapability())
        self.registry.register(BrowserCapability())
        self.registry.register(CodingCapability())

    async def execute(self, task):

        await self.scheduler.submit(task)

        task = await self.scheduler.next_task()

        context = builder.build(task, self.registry)

        task = await middleware.before(task, context)

        result = await self.executor.execute(task, context)

        return await middleware.after(task, result, context)

    async def initialize(self):
        await self.registry.initialize()

    async def shutdown(self):
        await self.registry.shutdown()

    async def health(self):

        data = health.report()

        data["queue"] = await self.scheduler.size()

        return data


kernel = AIKernel()
