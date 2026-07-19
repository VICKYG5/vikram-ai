from app.memory.store import memory_store
from app.memory.summary import memory_summary
from app.profile.store import profile_store


class MemoryContext:

    def build_messages(
        self,
        session_id,
        user_message,
        limit=30,
    ):

        history = memory_store.get_history(
            session_id,
            limit,
        )

        history = memory_summary.build(history)

        profile = profile_store.all(session_id)

        system = (
            "You are Vikram AI.\n"
            "Use memory whenever useful.\n"
        )

        if profile:

            system += "\nUser Profile:\n"

            for k, v in profile.items():
                system += f"- {k}: {v}\n"

        messages = [
            {
                "role": "system",
                "content": system,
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
