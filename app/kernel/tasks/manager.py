from app.kernel.tasks.queue import queue
from app.kernel.tasks.history import history


class TaskManager:

    async def submit(self, task):
        history.add(task)
        await queue.put(task)

    async def next(self):
        return await queue.get()

    def pending(self):
        return queue.size()


manager = TaskManager()
