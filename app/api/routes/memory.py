from fastapi import APIRouter

from app.memory.store import memory_store

router = APIRouter(prefix="/memory", tags=["Memory"])


@router.get("/history/{session_id}")
async def history(session_id: str):
    return {
        "session_id": session_id,
        "messages": memory_store.get_history(session_id),
    }


@router.delete("/history/{session_id}")
async def clear(session_id: str):
    memory_store.clear_session(session_id)
    return {
        "status": "cleared",
        "session_id": session_id,
    }


@router.get("/sessions")
async def sessions():
    return {
        "sessions": memory_store.list_sessions(),
    }


@router.get("/stats")
async def stats():
    return memory_store.stats()
