from app.memory.context import memory_context
from app.memory.store import memory_store
from app.profile.extractor import extract_profile
from app.providers.registry import provider_manager

from app.plugins.router import plugin_router


class AIService:

    async def chat(self, prompt: str, session_id="default"):

        extract_profile(session_id, prompt)

        plugin_response = await plugin_router.handle(prompt)

        if plugin_response is not None:
            memory_store.add_message(session_id, "user", prompt)
            memory_store.add_message(session_id, "assistant", plugin_response)
            return plugin_response

        provider = provider_manager.get_active()

        messages = memory_context.build_messages(
            session_id=session_id,
            user_message=prompt,
        )

        response = await provider.chat(messages)

        memory_store.add_message(session_id, "user", prompt)
        memory_store.add_message(session_id, "assistant", response)

        return response

    def status(self):
        return provider_manager.status()

    async def health(self):
        return await provider_manager.get_active().health()


ai_service = AIService()
