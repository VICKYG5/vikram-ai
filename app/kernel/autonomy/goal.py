"""
Autonomous Goal
"""

from dataclasses import dataclass, field
from time import time
from uuid import uuid4


@dataclass
class Goal:

    id: str = field(default_factory=lambda: str(uuid4()))
    objective: str = ""
    status: str = "pending"
    created_at: float = field(default_factory=time)
