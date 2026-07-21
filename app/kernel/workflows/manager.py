"""
Workflow Manager
"""

from app.kernel.workflows.dispatcher import workflow_dispatcher
from app.kernel.workflows.registry import workflow_registry


class WorkflowManager:

    async def execute(self, task, context):

        workflow = task.metadata.get(
            "capability",
            "chat",
        )

        return await workflow_dispatcher.dispatch(
            workflow,
            task,
            context,
        )

    def statistics(self):
        return workflow_registry.statistics()


workflow_manager = WorkflowManager()
