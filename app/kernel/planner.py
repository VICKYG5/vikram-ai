"""
Vikram AI Planner
"""

from __future__ import annotations

from app.kernel.models.task import Task


class Planner:
    """
    Simple planner.

    Future versions will support:
    - Multi-step planning
    - Tool selection
    - Capability routing
    - Reflection
    - Autonomous execution
    """

    async def plan(self, prompt: str, session_id: str = "default") -> Task:

        return Task(
            prompt=prompt,
            metadata={
                "session_id": session_id,
                "capability": "chat",
            },
        )
