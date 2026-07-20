"""
Chat Capability
"""
from __future__ import annotations

from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result
from app.kernel.models.task import Task
from app.memory.context import memory_context
from app.memory.store import memory_store
from app.profile.extractor import extract_profile
from app.providers.registry import provider_manager
from app.tools.selector import plugin_router


class ChatCapability(Capability):

    name = "chat"
    description = "Default conversational capability."

    async def can_handle(self, task: Task) -> bool:
        return True

    async def execute(self, task: Task, context: dict | None = None) -> Result:

        session_id = task.metadata.get("session_id", "default")

        prompt = task.prompt

        extract_profile(session_id, prompt)

        plugin_response = await plugin_router.handle(prompt)

        if plugin_response is not None:

            memory_store.add_message(session_id, "user", prompt)
            memory_store.add_message(session_id, "assistant", plugin_response)

            return Result.ok(
                output=plugin_response,
                capability=self.name,
                task_id=str(task.id),
            )

        provider = provider_manager.get_active()

        messages = memory_context.build_messages(
            session_id=session_id,
            user_message=prompt,
        )

        response = await provider.chat(messages)

        memory_store.add_message(session_id, "user", prompt)
        memory_store.add_message(session_id, "assistant", response)

        return Result.ok(
            output=response,
            capability=self.name,
            task_id=str(task.id),
        )
