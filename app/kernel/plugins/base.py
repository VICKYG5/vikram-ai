"""
Plugin Base
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Plugin(ABC):

    name = "plugin"

    @abstractmethod
    async def execute(self, task, context):
        raise NotImplementedError
