from __future__ import annotations

from abc import ABC, abstractmethod


class BaseProvider(ABC):

    name = "base"

    @abstractmethod
    async def chat(self, messages, **kwargs):
        raise NotImplementedError

    async def health(self):
        return {
            "provider": self.name,
            "healthy": True,
        }
