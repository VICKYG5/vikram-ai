"""
Kernel Event Bus
"""
from __future__ import annotations


class EventBus:

    def __init__(self):
        self._handlers = {}

    def subscribe(self, event, handler):
        self._handlers.setdefault(event, []).append(handler)

    async def emit(self, event, payload=None):
        for handler in self._handlers.get(event, []):
            await handler(payload)


events = EventBus()
