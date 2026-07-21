"""
Storage Backend
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class StorageBackend(ABC):

    @abstractmethod
    async def get(self, key):
        raise NotImplementedError

    @abstractmethod
    async def set(self, key, value):
        raise NotImplementedError

    @abstractmethod
    async def delete(self, key):
        raise NotImplementedError
