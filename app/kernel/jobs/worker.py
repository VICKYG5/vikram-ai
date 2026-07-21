"""
Background Worker
"""

import asyncio

from app.kernel.jobs.manager import job_manager


class Worker:

    async def run(self, name, coro):

        job = job_manager.create(name)

        try:

            result = await coro

            job_manager.complete(job.id, result)

        except Exception as exc:

            job_manager.fail(job.id, str(exc))

        return job


worker = Worker()
