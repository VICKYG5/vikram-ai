import re

from app.profile.store import profile_store


def extract_profile(session_id: str, text: str):
    patterns = [
        (r"my name is (.+)", "name"),
        (r"i live in (.+)", "city"),
        (r"my favorite language is (.+)", "language"),
    ]

    lower = text.lower()

    for pattern, key in patterns:
        match = re.search(pattern, lower)
        if match:
            value = match.group(1).strip().title()
            profile_store.set(session_id, key, value)
