"""
Autonomous Executor
"""

from app.kernel.jobs.worker import worker


class AutonomousExecutor:

    async def submit(self, name, coro):
        return await worker.run(name, coro)


executor = AutonomousExecutor()
