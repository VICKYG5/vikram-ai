"""
Browser Capability
"""

from __future__ import annotations

from app.capabilities.browser.client import browser_client
from app.kernel.interfaces.capability import Capability
from app.kernel.models.result import Result


class BrowserCapability(Capability):

    name = "browser"
    description = "Browser capability"

    async def can_handle(self, task):
        return task.metadata.get("capability") == "browser"

    async def execute(self, task, context):

        query = task.metadata.get("query", task.prompt)

        data = await browser_client.search(query)

        return Result.ok(
            output=data,
            capability=self.name,
            task_id=str(task.id),
        )
