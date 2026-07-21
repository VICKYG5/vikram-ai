"""
Kernel Job
"""

from dataclasses import dataclass, field
from time import time
from uuid import uuid4


@dataclass
class Job:

    id: str = field(default_factory=lambda: str(uuid4()))
    name: str = ""
    status: str = "pending"
    created_at: float = field(default_factory=time)
    result = None
