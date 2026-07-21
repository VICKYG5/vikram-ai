"""
Kernel Session Store
"""

from app.kernel.storage.memory import memory_storage


class SessionStore:

    async def load(self, session_id):
        return await memory_storage.get(session_id)

    async def save(self, session_id, value):
        await memory_storage.set(session_id, value)

    async def clear(self, session_id):
        await memory_storage.delete(session_id)


session_store = SessionStore()
