"""
Agent Orchestrator
"""

from app.agents.planner.task_router import task_router
from app.kernel.events.bus import event_bus
from app.kernel.events.events import (
    TASK_STARTED,
    TASK_COMPLETED,
    TASK_FAILED,
)
from app.kernel.workflows.dispatcher import workflow_dispatcher


class AgentOrchestrator:

    async def execute(self, task, context):

        workflow = task_router.route(task)

        await event_bus.publish(TASK_STARTED, task)

        try:

            result = await workflow_dispatcher.dispatch(
                workflow,
                task,
                context,
            )

            await event_bus.publish(TASK_COMPLETED, task)

            return result

        except Exception:

            await event_bus.publish(TASK_FAILED, task)

            raise


orchestrator = AgentOrchestrator()
