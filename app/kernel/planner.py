"""
Planner
"""
from uuid import uuid4

from app.kernel.models.task import Task


class Planner:

    BROWSER_HINTS = (
        "search", "browse", "web", "research", "find", "lookup",
        "look up", "weather", "news", "price", "stock", "who is",
        "what is", "where is", "when is"
    )

    TERMINAL_HINTS = (
        "terminal", "command", "cmd", "bash", "shell", "linux",
        "ubuntu", "apt", "pip", "git", "docker", "systemctl",
        "disk", "memory", "cpu"
    )

    CODING_HINTS = (
        "python", "code", "coding", "bug", "error", "fix",
        "debug", "implement", "function", "class", "fastapi",
        "api", "json", "script"
    )

    async def plan(
        self,
        prompt,
        session_id="default",
    ):
        text = prompt.lower().strip()

        capability = "chat"

        metadata = {
            "session_id": session_id,
        }

        if any(word in text for word in self.TERMINAL_HINTS):
            capability = "terminal"
            metadata["command"] = prompt

        elif any(word in text for word in self.BROWSER_HINTS):
            capability = "browser"
            metadata["query"] = prompt

        elif any(word in text for word in self.CODING_HINTS):
            capability = "coding"

        metadata["capability"] = capability

        return Task(
            id=str(uuid4()),
            prompt=prompt,
            metadata=metadata,
        )
