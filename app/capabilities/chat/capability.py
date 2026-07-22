"""
Chat Capability
"""

from __future__ import annotations

import json

from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result
from app.memory.context import memory_context
from app.memory.store import memory_store
from app.profile.extractor import extract_profile
from app.providers.router.router import provider_router
from app.tools.selector import plugin_router


class ChatCapability(Capability):
    name = "chat"
    description = "Default conversational capability."

    async def can_handle(self, task):
        return task.metadata.get("capability", "chat") == "chat"

    async def execute(self, task, context):
        session_id = task.metadata.get("session_id", "default")
        prompt = task.prompt

        extract_profile(session_id, prompt)

        plugin = await plugin_router.handle(prompt)

        if plugin is not None:
            memory_store.add_message(session_id, "user", prompt)
            memory_store.add_message(session_id, "assistant", plugin)

            return Result.ok(
                output=plugin,
                capability=self.name,
                task_id=str(task.id),
            )

        browser_result = context.result("browser")

        if browser_result and browser_result.success:
            browser_text = json.dumps(
                browser_result.output,
                indent=2,
                ensure_ascii=False,
            )

            prompt = (
                f"{task.prompt}\n\n"
                "Browser Results:\n"
                f"{browser_text}\n\n"
                "Answer the user using the browser results when relevant."
            )

        messages = memory_context.build_messages(
            session_id=session_id,
            user_message=prompt,
        )

        response = await provider_router.chat(messages)

        memory_store.add_message(
            session_id,
            "user",
            task.prompt,
        )

        memory_store.add_message(
            session_id,
            "assistant",
            response.text,
        )

        return Result.ok(
            output=response.text,
            capability=self.name,
            task_id=str(task.id),
        )
