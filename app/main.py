from fastapi import FastAPI, HTTPException

from app.config import get_settings
from app.core.logging import setup_logging
from app.models.chat import ChatRequest
from app.providers.gemini import GeminiProvider
from app.router import AIRouter


logger = setup_logging()
settings = get_settings()

router = AIRouter()
router.register("gemini", GeminiProvider())

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
)


@app.on_event("startup")
async def startup_event():
    logger.info("🚀 Vikram AI server started")


@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {
        "app": settings.app_name,
        "status": "running",
        "version": settings.version,
    }


@app.get("/health")
async def health():
    logger.info("Health endpoint accessed")
    return {
        "status": "healthy",
    }


@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        reply = await router.chat("gemini", request.message)
        return {
            "response": reply
        }
    except Exception as e:
        logger.exception("Chat request failed")
        raise HTTPException(status_code=500, detail=str(e))
