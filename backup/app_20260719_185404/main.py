from fastapi import FastAPI

from app.api.routes import (
    chat_router,
    health_router,
    memory_router,
    profile_router,
    root_router,
)
from app.config import get_settings
from app.core.logging import setup_logging
from app.memory.database import init_db
from app.services.ai_service import ai_service

settings = get_settings()
logger = setup_logging()

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
)

@app.on_event("startup")
async def startup():
    init_db()
    logger.info("🧠 Memory database initialized")
    logger.info("🚀 Vikram AI started")

@app.get("/status")
async def status():
    return ai_service.status()

app.include_router(root_router)
app.include_router(health_router)
app.include_router(chat_router)
app.include_router(memory_router)
app.include_router(profile_router)
