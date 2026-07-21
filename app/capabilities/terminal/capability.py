"""
Terminal Capability
"""

from __future__ import annotations

from app.capabilities.terminal.client import terminal_client
from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result


class TerminalCapability(Capability):

    name = "terminal"
    description = "Terminal capability"

    async def can_handle(self, task):
        return task.metadata.get("capability") == "terminal"

    async def execute(self, task, context):

        command = task.metadata.get("command", "")

        if not command:
            return Result.fail(
                error="No command supplied.",
                capability=self.name,
                task_id=str(task.id),
            )

        data = await terminal_client.run(command)

        if data["returncode"] != 0:
            return Result.fail(
                error=data["stderr"],
                capability=self.name,
                task_id=str(task.id),
            )

        return Result.ok(
            output=data["stdout"],
            capability=self.name,
            task_id=str(task.id),
        )
