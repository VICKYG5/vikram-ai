from dataclasses import dataclass


@dataclass
class UserProfile:
    session_id: str
    key: str
    value: str
