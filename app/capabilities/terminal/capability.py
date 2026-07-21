"""
Terminal Capability
"""
from __future__ import annotations

import asyncio

from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result


class TerminalCapability(Capability):

    name = "terminal"
    description = "Execute terminal commands."

    async def can_handle(self, task):

        return task.metadata.get("capability") == "terminal"

    async def execute(self, task, context):

        command = task.metadata.get("command")

        if not command:
            return Result.fail(
                error="No command supplied.",
                capability=self.name,
                task_id=str(task.id),
            )

        try:

            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=30,
            )

            output = stdout.decode().strip()

            error = stderr.decode().strip()

            if process.returncode != 0:
                return Result.fail(
                    error=error or "Command failed.",
                    capability=self.name,
                    task_id=str(task.id),
                )

            return Result.ok(
                output=output,
                capability=self.name,
                task_id=str(task.id),
            )

        except asyncio.TimeoutError:

            process.kill()

            return Result.fail(
                error="Command timed out.",
                capability=self.name,
                task_id=str(task.id),
            )
