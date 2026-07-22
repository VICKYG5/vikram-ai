"""
Workflow Dispatcher
"""
from app.kernel.workflows.registry import workflow_registry


class WorkflowDispatcher:

    async def dispatch(
        self,
        name,
        task,
        context,
    ):
        workflow = workflow_registry.get(name)

        if workflow is None:
            raise RuntimeError(
                f"Workflow '{name}' not found."
            )

        task, context = await workflow.before(
            task,
            context,
        )

        result = await workflow.run(
            task,
            context,
        )

        return await workflow.after(
            task,
            result,
            context,
        )


workflow_dispatcher = WorkflowDispatcher()
