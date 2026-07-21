"""
Planner
"""

from uuid import uuid4

from app.kernel.models.task import Task


class Planner:

    async def plan(self, prompt, session_id="default"):

        text = prompt.lower().strip()

        capability = "chat"

        metadata = {
            "session_id": session_id,
        }

        if text.startswith(("run ", "cmd ", "terminal ")):
            capability = "terminal"
            metadata["command"] = prompt.split(" ", 1)[1] if " " in prompt else ""

        elif text.startswith(("search ", "browse ", "web ", "research ")):
            capability = "browser"
            metadata["query"] = prompt
            metadata["research"] = text.startswith("research ")

        elif text.startswith(("code ", "python ", "fix ", "write ")):
            capability = "coding"

        metadata["capability"] = capability

        return Task(
            id=uuid4(),
            prompt=prompt,
            metadata=metadata,
        )
