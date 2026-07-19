"""
Vikram AI Priority Scheduler
"""

from __future__ import annotations

import asyncio
import heapq
from dataclasses import dataclass, field
from typing import List

from app.kernel.models.task import Task, TaskPriority


_PRIORITY_MAP = {
    TaskPriority.CRITICAL: 0,
    TaskPriority.HIGH: 1,
    TaskPriority.NORMAL: 2,
    TaskPriority.LOW: 3,
}


@dataclass(order=True)
class QueueItem:
    priority: int
    sequence: int
    task: Task = field(compare=False)


class Scheduler:
    """
    Simple priority scheduler.
    """

    def __init__(self):
        self._queue: List[QueueItem] = []
        self._sequence = 0
        self._lock = asyncio.Lock()

    async def submit(self, task: Task):
        async with self._lock:
            heapq.heappush(
                self._queue,
                QueueItem(
                    priority=_PRIORITY_MAP[task.priority],
                    sequence=self._sequence,
                    task=task,
                ),
            )
            self._sequence += 1

    async def next_task(self):
        async with self._lock:
            if not self._queue:
                return None

            return heapq.heappop(self._queue).task

    async def clear(self):
        async with self._lock:
            self._queue.clear()

    async def size(self):
        async with self._lock:
            return len(self._queue)

    async def empty(self):
        return await self.size() == 0
