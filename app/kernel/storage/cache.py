"""
Kernel Cache
"""

from app.kernel.storage.memory import memory_storage


class Cache:

    async def get(self, key):
        return await memory_storage.get(key)

    async def set(self, key, value):
        await memory_storage.set(key, value)

    async def delete(self, key):
        await memory_storage.delete(key)


cache = Cache()
