from app.memory.store import memory_store
from app.profile.extractor import extract_profile
from app.providers.registry import provider_manager


class AIService:

    async def chat(self, prompt: str, session_id: str = "default"):
        provider = provider_manager.get_active()

        extract_profile(session_id, prompt)

        history = memory_store.get_history(session_id)

        history.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        response = await provider.chat(history)

        memory_store.add_message(session_id, "user", prompt)
        memory_store.add_message(session_id, "assistant", response)

        return response

    def status(self):
        return provider_manager.status()

    async def health(self):
        provider = provider_manager.get_active()
        return await provider.health()


ai_service = AIService()
