"""
Terminal Workflow
"""

from app.kernel.workflows.base import Workflow
from app.agents.terminal_agent import TerminalAgent


class TerminalWorkflow(Workflow):

    name = "terminal"

    def __init__(self):
        self.agent = TerminalAgent()

    async def run(self, task, context):
        return await self.agent.run(task, context)
