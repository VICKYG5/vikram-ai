"""
Kernel Memory Store
"""

class MemoryStore:

    def __init__(self):
        self._memory = {}

    def get(self, session_id):
        return self._memory.setdefault(session_id, [])

    def add(self, session_id, role, content):
        self.get(session_id).append(
            {
                "role": role,
                "content": content,
            }
        )

    def clear(self, session_id):
        self._memory.pop(session_id, None)


memory_store = MemoryStore()
