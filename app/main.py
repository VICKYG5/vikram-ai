"""
Vikram AI
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.health import router as health_router
from app.api.routes.memory import router as memory_router
from app.api.routes.profile import router as profile_router
from app.api.routes.root import router as root_router

from app.kernel.api import router as kernel_router
from app.kernel.bootstrap import startup, shutdown


@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup()
    yield
    await shutdown()


app = FastAPI(
    title="Vikram AI",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(root_router)
app.include_router(health_router)
app.include_router(chat_router)
app.include_router(memory_router)
app.include_router(profile_router)
app.include_router(kernel_router)
