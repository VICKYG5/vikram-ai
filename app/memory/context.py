from app.memory.store import memory_store
from app.profile.store import profile_store


class MemoryContext:

    def build_messages(self, session_id: str, user_message: str, limit: int = 20):
        history = memory_store.get_history(session_id, limit)
        profile = profile_store.all(session_id)

        system_prompt = (
            "You are Vikram AI, a helpful personal AI assistant.\n"
            "Remember user information whenever relevant.\n"
        )

        if profile:
            system_prompt += "\nKnown User Profile:\n"

            for key, value in profile.items():
                system_prompt += f"- {key}: {value}\n"

        messages = [
            {
                "role": "system",
                "content": system_prompt,
            }
        ]

        messages.extend(history)

        messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        return messages


memory_context = MemoryContext()
