"""
Agent Orchestrator
"""

from app.agents.router import agent_router
from app.agents.planner.task_router import task_router


class AgentOrchestrator:

    async def execute(self, task, context):

        name = task_router.route(task)

        agent = agent_router.get(name)

        if agent is None:
            raise RuntimeError(f"Agent '{name}' not found.")

        return await agent.run(task, context)


orchestrator = AgentOrchestrator()
