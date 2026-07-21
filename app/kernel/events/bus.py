"""
Event Bus
"""

from __future__ import annotations


class EventBus:

    def __init__(self):
        self._listeners = {}

    def subscribe(self, event, callback):
        self._listeners.setdefault(event, []).append(callback)

    async def publish(self, event, payload=None):

        for callback in self._listeners.get(event, []):
            await callback(payload)


event_bus = EventBus()
