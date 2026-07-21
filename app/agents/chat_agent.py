"""
Chat Agent
"""

from app.agents.base import Agent
from app.kernel.memory.context import context
from app.kernel.memory.store import memory_store
from app.providers.router.router import provider_router


class ChatAgent(Agent):

    name = "chat"

    async def run(self, task, ctx):

        session = task.metadata.get("session_id", "default")

        messages = context.build(
            session,
            task.prompt,
        )

        response = await provider_router.generate(messages)

        memory_store.add(session, "user", task.prompt)
        memory_store.add(session, "assistant", response)

        return task.result_class.ok(
            output=response,
            capability="chat",
            task_id=str(task.id),
        )
