"""
Browser Workflow
"""

from app.kernel.workflows.base import Workflow
from app.agents.browser_agent import BrowserAgent


class BrowserWorkflow(Workflow):

    name = "browser"

    def __init__(self):
        self.agent = BrowserAgent()

    async def run(self, task, context):
        return await self.agent.run(task, context)
