"""
Vikram AI Kernel
"""
from __future__ import annotations

from app.capabilities.browser.capability import BrowserCapability
from app.capabilities.chat.capability import ChatCapability
from app.capabilities.coding.capability import CodingCapability
from app.capabilities.terminal.capability import TerminalCapability
from app.kernel.config.feature_flags import flags
from app.kernel.dispatcher import dispatcher
from app.kernel.executor import Executor
from app.kernel.health import health
from app.kernel.pipeline.context_builder import builder
from app.kernel.pipeline.middleware import middleware
from app.kernel.pipeline.router import router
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

        if dispatcher.enabled("terminal"):
            self.registry.register(TerminalCapability())

        if dispatcher.enabled("browser"):
            self.registry.register(BrowserCapability())

        if dispatcher.enabled("coding"):
            self.registry.register(CodingCapability())

    async def execute(self, task):
        await self.scheduler.submit(task)
        task = await self.scheduler.next()

        context = builder.build(task, self.registry)

        task = await middleware.before(task, context)

        execution_plan = router.route(task)

        last_result = None

        for capability in execution_plan:
            task.metadata["capability"] = capability

            last_result = await self.executor.execute(
                task,
                context,
            )

            if not last_result.success:
                break

        return await middleware.after(
            task,
            last_result,
            context,
        )

    async def initialize(self):
        await self.registry.initialize()

    async def shutdown(self):
        await self.registry.shutdown()

    async def health(self):
        data = health.report()
        data["features"] = flags.__dict__
        data["queue"] = self.scheduler.size()
        return data


kernel = AIKernel()
