"""
Kernel API Router
"""

from fastapi import APIRouter

from app.kernel.autonomy.manager import autonomy_manager
from app.kernel.health import health
from app.kernel.jobs.manager import job_manager
from app.kernel.workflows.manager import workflow_manager
from app.kernel.plugins.registry import plugin_registry
from app.kernel.tools.registry import tool_registry
from app.kernel.services.registry import service_registry
from app.providers.router.router import provider_router

router = APIRouter(prefix="/kernel", tags=["kernel"])


@router.get("/health")
async def kernel_health():
    return health.report()


@router.get("/status")
async def kernel_status():
    return {
        "provider": provider_router.status(),
        "health": health.report(),
    }


@router.get("/registry")
async def registry():
    return {
        "agents": health.report()["agents"],
        "workflows": workflow_manager.statistics(),
        "plugins": plugin_registry.statistics(),
        "tools": tool_registry.statistics(),
        "services": service_registry.statistics(),
        "jobs": job_manager.statistics(),
        "goals": autonomy_manager.statistics(),
    }


@router.get("/jobs")
async def jobs():
    return job_manager.statistics()


@router.get("/workflows")
async def workflows():
    return workflow_manager.statistics()
