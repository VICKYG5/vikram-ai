"""
Kernel Context Builder
"""
from app.kernel.context import KernelContext


class ContextBuilder:

    def build(
        self,
        task,
        registry,
    ):
        ctx = KernelContext(
            session_id=task.metadata.get(
                "session_id",
                "default",
            ),
        )

        ctx.metadata.update(task.metadata)

        ctx.set("task", task)
        ctx.set("registry", registry)

        return ctx


builder = ContextBuilder()
