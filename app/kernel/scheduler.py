"""
Kernel Scheduler
"""
from __future__ import annotations

import asyncio


class Scheduler:

    def __init__(self):
        self._queue = asyncio.Queue()

    async def submit(self, task):
        await self._queue.put(task)

    async def next(self):
        return await self._queue.get()

    def size(self):
        return self._queue.qsize()

    def empty(self):
        return self._queue.empty()


scheduler = Scheduler()
