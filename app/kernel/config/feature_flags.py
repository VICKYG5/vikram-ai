"""
Feature Flags
"""

from dataclasses import dataclass


@dataclass
class FeatureFlags:

    browser=True
    terminal=True
    coding=True
    plugins=True
    agents=True
    jobs=True
    metrics=True
    storage=True
    services=True


flags=FeatureFlags()
