"""
Kernel Context Builder
"""

from app.kernel.memory.store import memory_store


class Context:

    def build(self, session_id, prompt):

        messages = list(memory_store.get(session_id))

        messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        return messages


context = Context()
