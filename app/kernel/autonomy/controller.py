"""
Autonomous Controller
"""

from app.kernel.autonomy.executor import executor
from app.kernel.autonomy.planner import planner


class AutonomousController:

    async def start(self, objective, coro):

        goal = planner.plan(objective)

        job = await executor.submit(goal.objective, coro)

        return {
            "goal": goal.id,
            "job": job.id,
        }


controller = AutonomousController()
