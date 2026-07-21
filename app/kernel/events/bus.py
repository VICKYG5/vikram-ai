"""
Event Bus
"""

from __future__ import annotations

from app.kernel.metrics.collector import metrics


class EventBus:

    def __init__(self):
        self._listeners = {}

    def subscribe(self, event, callback):
        self._listeners.setdefault(event, []).append(callback)

    async def publish(self, event, payload=None):

        metrics.increment(event)

        for callback in self._listeners.get(event, []):
            await callback(payload)


event_bus = EventBus()
