"""
Chat Agent
"""

from app.agents.base import Agent
from app.capabilities.chat.capability import ChatCapability


class ChatAgent(Agent):

    name = "chat"

    def __init__(self):
        self.capability = ChatCapability()

    async def run(self, task, context):
        return await self.capability.execute(task, context)
