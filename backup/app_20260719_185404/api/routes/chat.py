from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ai_service import ai_service

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"


@router.post("/chat")
async def chat(req: ChatRequest):
    answer = await ai_service.chat(
        prompt=req.message,
        session_id=req.session_id,
    )

    return {
        "response": answer
    }
