"""
Kernel Health
"""

from app.agents.router import agent_router
from app.kernel.jobs.worker import worker


class Health:

    def report(self):

        return {
            "agents": agent_router.statistics(),
            "running_jobs": worker.running(),
        }


health = Health()
