"""
Coding Agent
"""

from app.agents.base import Agent
from app.capabilities.coding.capability import CodingCapability


class CodingAgent(Agent):

    name = "coding"

    def __init__(self):
        self.capability = CodingCapability()

    async def run(self, task, context):
        return await self.capability.execute(task, context)
