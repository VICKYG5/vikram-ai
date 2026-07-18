from fastapi import FastAPI
from app.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
)


@app.get("/")
async def root():
    return {
        "app": settings.app_name,
        "status": "running",
        "version": settings.version,
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
    }
