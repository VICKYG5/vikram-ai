"""
Agent Orchestrator
"""

from app.agents.router import agent_router
from app.agents.planner.task_router import task_router
from app.kernel.events.bus import event_bus
from app.kernel.events.events import (
    TASK_STARTED,
    TASK_COMPLETED,
    TASK_FAILED,
)


class AgentOrchestrator:

    async def execute(self, task, context):

        name = task_router.route(task)

        agent = agent_router.get(name)

        if agent is None:
            raise RuntimeError(f"Agent '{name}' not found.")

        await event_bus.publish(TASK_STARTED, task)

        try:

            result = await agent.run(task, context)

            await event_bus.publish(TASK_COMPLETED, task)

            return result

        except Exception:

            await event_bus.publish(TASK_FAILED, task)

            raise


orchestrator = AgentOrchestrator()
