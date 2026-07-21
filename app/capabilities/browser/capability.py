"""
Browser Capability
"""

from __future__ import annotations

from app.browser.manager import browser_manager
from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result


class BrowserCapability(Capability):
    name = "browser"
    description = "Browser capability"

    async def can_handle(self, task):
        return task.metadata.get("capability") == "browser"

    async def execute(self, task, context):
        query = task.metadata.get("query", task.prompt)

        response = await browser_manager.search(query)

        return Result.ok(
            output=response.to_dict(),
            capability=self.name,
            task_id=str(task.id),
        )
