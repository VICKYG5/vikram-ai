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
    memory: dict[str, Any] = field(default_factory=dict)
    state: dict[str, Any] = field(default_factory=dict)

    workflow_results: dict[str, Any] = field(default_factory=dict)
    execution_history: list[str] = field(default_factory=list)

    def get(self, key, default=None):
        return self.state.get(key, default)

    def set(self, key, value):
        self.state[key] = value

    def update(self, values):
        self.state.update(values)

    def save_result(self, workflow, result):
        self.workflow_results[workflow] = result
        self.execution_history.append(workflow)

    def result(self, workflow, default=None):
        return self.workflow_results.get(workflow, default)

    def reset(self):
        self.state.clear()
        self.memory.clear()
        self.workflow_results.clear()
        self.execution_history.clear()
