"""
Kernel Metrics
"""

from collections import Counter


class MetricsCollector:

    def __init__(self):
        self.counters = Counter()

    def increment(self, name, value=1):
        self.counters[name] += value

    def get(self):
        return dict(self.counters)

    def reset(self):
        self.counters.clear()


metrics = MetricsCollector()
