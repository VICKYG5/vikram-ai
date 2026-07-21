"""
Coding Workflow
"""

from app.kernel.workflows.base import Workflow
from app.agents.coding_agent import CodingAgent


class CodingWorkflow(Workflow):

    name = "coding"

    def __init__(self):
        self.agent = CodingAgent()

    async def run(self, task, context):
        return await self.agent.run(task, context)
