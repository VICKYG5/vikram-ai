"""
Kernel Service Base
"""

from __future__ import annotations

from abc import ABC


class Service(ABC):

    name = "service"

    async def start(self):
        return

    async def stop(self):
        return
