"""
Terminal Agent
"""

from app.agents.base import Agent
from app.capabilities.terminal.capability import TerminalCapability


class TerminalAgent(Agent):

    name = "terminal"

    def __init__(self):
        self.capability = TerminalCapability()

    async def run(self, task, context):
        return await self.capability.execute(task, context)
