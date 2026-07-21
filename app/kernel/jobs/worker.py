"""
Background Worker
"""

import asyncio

from app.kernel.jobs.manager import job_manager


class Worker:

    def __init__(self):
        self.tasks = set()

    async def run(self, name, coro):

        job = job_manager.create(name)

        async def wrapper():

            try:

                result = await coro

                job_manager.complete(job.id, result)

            except Exception as exc:

                job_manager.fail(job.id, str(exc))

        task = asyncio.create_task(wrapper())

        self.tasks.add(task)

        task.add_done_callback(self.tasks.discard)

        return job

    def running(self):

        return len(self.tasks)


worker = Worker()
