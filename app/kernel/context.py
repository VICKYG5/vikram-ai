"""
Kernel Context
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class KernelContext:

    session_id: str

    user_id: str = "anonymous"

    metadata: dict[str, Any] = field(default_factory=dict)

    state: dict[str, Any] = field(default_factory=dict)

    def get(self, key: str, default=None):

        return self.state.get(key, default)

    def set(self, key: str, value):

        self.state[key] = value

    def update(self, values: dict):

        self.state.update(values)

    def clear(self):

        self.state.clear()
