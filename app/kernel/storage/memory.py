"""
In-Memory Storage
"""

from app.kernel.storage.base import StorageBackend


class MemoryStorage(StorageBackend):

    def __init__(self):
        self._data = {}

    async def get(self, key):
        return self._data.get(key)

    async def set(self, key, value):
        self._data[key] = value

    async def delete(self, key):
        self._data.pop(key, None)


memory_storage = MemoryStorage()
