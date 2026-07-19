from fastapi import APIRouter

from app.config import get_settings

router = APIRouter()

settings = get_settings()


@router.get("/")
async def root():
    return {
        "app": settings.app_name,
        "status": "running",
        "version": settings.version,
    }
