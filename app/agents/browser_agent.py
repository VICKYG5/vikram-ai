"""
Browser Agent
"""

from app.agents.base import Agent
from app.capabilities.browser.capability import BrowserCapability


class BrowserAgent(Agent):

    name = "browser"

    def __init__(self):
        self.capability = BrowserCapability()

    async def run(self, task, context):
        return await self.capability.execute(task, context)
