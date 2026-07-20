from app.kernel.workflows.base import Workflow


class ChatWorkflow(Workflow):

    name = "chat"

    async def run(self, task, context):

        capability = context["registry"].get("chat")

        return await capability.execute(task, context)
