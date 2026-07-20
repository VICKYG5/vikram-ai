from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4


class TaskPriority(str, Enum):
    LOW="low"
    NORMAL="normal"
    HIGH="high"
    CRITICAL="critical"


class TaskStatus(str, Enum):
    PENDING="pending"
    RUNNING="running"
    COMPLETED="completed"
    FAILED="failed"
    CANCELLED="cancelled"


@dataclass
class Task:

    prompt:str

    priority:TaskPriority=TaskPriority.NORMAL

    metadata:dict[str,Any]=field(default_factory=dict)

    id:str=field(default_factory=lambda:str(uuid4()))

    parent_id:str|None=None

    status:TaskStatus=TaskStatus.PENDING

    retries:int=0

    max_retries:int=1

    created_at:datetime=field(default_factory=datetime.utcnow)

    updated_at:datetime=field(default_factory=datetime.utcnow)

    result:Any=None

    error:str|None=None

    def start(self):
        self.status=TaskStatus.RUNNING
        self.updated_at=datetime.utcnow()

    def complete(self,result):
        self.status=TaskStatus.COMPLETED
        self.result=result
        self.updated_at=datetime.utcnow()

    def fail(self,error):
        self.status=TaskStatus.FAILED
        self.error=str(error)
        self.updated_at=datetime.utcnow()
