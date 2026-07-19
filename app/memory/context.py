from app.memory.store import memory_store


class MemoryContext:

    def build_messages(self, session_id: str, user_message: str, limit: int = 20):
        history = memory_store.get_history(session_id, limit)

        messages = []

        messages.append({
            "role": "system",
            "content": (
                "You are Vikram AI, a helpful personal AI assistant. "
                "Use previous conversation whenever it is relevant."
            )
        })

        messages.extend(history)

        messages.append({
            "role": "user",
            "content": user_message
        })

        return messages


memory_context = MemoryContext()
