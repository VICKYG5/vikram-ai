from .root import router as root_router
from .health import router as health_router
from .chat import router as chat_router
from .memory import router as memory_router
from .profile import router as profile_router

__all__ = [
    "root_router",
    "health_router",
    "chat_router",
    "memory_router",
    "profile_router",
]
