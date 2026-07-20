"""
Vikram AI Capability Registry
"""

from __future__ import annotations

from typing import Dict, List, Optional

from app.kernel.interfaces.capability import Capability


class CapabilityRegistry:
    """
    Stores and manages all registered capabilities.
    """

    def __init__(self):
        self._capabilities: Dict[str, Capability] = {}

    def register(self, capability: Capability) -> None:
        """
        Register a capability instance.
        """
        if capability.name in self._capabilities:
            raise ValueError(
                f"Capability '{capability.name}' already registered."
            )

        self._capabilities[capability.name] = capability

    def unregister(self, name: str) -> None:
        """
        Remove a capability.
        """
        self._capabilities.pop(name, None)

    def get(self, name: str) -> Optional[Capability]:
        """
        Return a capability by name.
        """
        return self._capabilities.get(name)

    def exists(self, name: str) -> bool:
        return name in self._capabilities

    def all(self) -> List[Capability]:
        return list(self._capabilities.values())

    def names(self) -> List[str]:
        return sorted(self._capabilities.keys())

    async def initialize(self):
        for capability in self._capabilities.values():
            await capability.initialize()

    async def shutdown(self):
        for capability in self._capabilities.values():
            await capability.shutdown()

    async def find_handler(self, task):
        """
        Return the first capability that accepts the task.
        """
        for capability in self._capabilities.values():
            try:
                if await capability.can_handle(task):
                    return capability
            except Exception:
                continue

        return None

    def __len__(self):
        return len(self._capabilities)

    def __contains__(self, item):
        return item in self._capabilities

    def __iter__(self):
        return iter(self._capabilities.values())

    def __repr__(self):
        return (
            f"<CapabilityRegistry "
            f"capabilities={len(self._capabilities)}>"
        )


    def statistics(self):
        return {
            "count":len(self._capabilities),
            "capabilities":self.names(),
        }
