from .root import router as root_router
from .health import router as health_router
from .chat import router as chat_router

__all__ = [
    "root_router",
    "health_router",
    "chat_router",
]
