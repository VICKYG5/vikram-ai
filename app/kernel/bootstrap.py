"""
Kernel Bootstrap
"""

from app.kernel.api import router as kernel_router
from app.kernel.kernel import kernel


async def startup():

    await kernel.initialize()


async def shutdown():

    await kernel.shutdown()


__all__ = [
    "kernel_router",
    "startup",
    "shutdown",
]
