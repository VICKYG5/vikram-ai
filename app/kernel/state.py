"""
Kernel Global State
"""
from __future__ import annotations


class KernelState:

    def __init__(self):
        self.values = {}

    def get(self, key, default=None):
        return self.values.get(key, default)

    def set(self, key, value):
        self.values[key] = value

    def update(self, values):
        self.values.update(values)

    def clear(self):
        self.values.clear()


state = KernelState()
