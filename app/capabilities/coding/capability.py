"""
Coding Capability
"""

from __future__ import annotations

from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result


class CodingCapability(Capability):

    name = "coding"
    description = "Coding capability"

    async def can_handle(self, task):
        return task.metadata.get("capability") == "coding"

    async def execute(self, task, context):

        prompt = task.prompt

        return Result.ok(
            output={
                "status": "ready",
                "prompt": prompt,
            },
            capability=self.name,
            task_id=str(task.id),
        )
