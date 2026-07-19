from app.memory.context import memory_context
from app.memory.store import memory_store
from app.profile.extractor import extract_profile
from app.providers.registry import provider_manager

from app.plugins.registry import plugin_manager


class AIService:

    async def chat(self, prompt: str, session_id: str = "default"):

        extract_profile(session_id, prompt)

        text = prompt.strip().lower()

        # Calculator
        if any(op in text for op in ["+","-","*","/","(",")"]):
            plugin = plugin_manager.get("calculator")
            if plugin:
                return await plugin.run(expression=prompt)

        # Time
        if "time" in text or "date" in text:
            plugin = plugin_manager.get("time")
            if plugin:
                return await plugin.run()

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
        provider = provider_manager.get_active()
        return await provider.health()


ai_service = AIService()
