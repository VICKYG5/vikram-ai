"""
Chat Workflow
"""

from app.kernel.workflows.base import Workflow
from app.agents.chat_agent import ChatAgent


class ChatWorkflow(Workflow):

    name = "chat"

    def __init__(self):
        self.agent = ChatAgent()

    async def run(self, task, context):
        return await self.agent.run(task, context)
