from fastapi import APIRouter
from app.profile.store import profile_store

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("/{session_id}")
async def get_profile(session_id: str):
    return profile_store.all(session_id)


@router.post("/{session_id}/{key}/{value}")
async def save_profile(session_id: str, key: str, value: str):
    profile_store.set(session_id, key, value)
    return {
        "status": "saved",
        "session_id": session_id,
        "key": key,
        "value": value,
    }
