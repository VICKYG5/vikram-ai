"""
Workflow Dispatcher
"""

from app.kernel.workflows.registry import workflow_registry


class WorkflowDispatcher:

    async def dispatch(self, name, task, context):

        workflow = workflow_registry.get(name)

        if workflow is None:
            raise RuntimeError(f"Workflow '{name}' not found.")

        return await workflow.run(task, context)


workflow_dispatcher = WorkflowDispatcher()
