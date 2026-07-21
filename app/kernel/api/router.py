"""
Kernel API Router
"""

from fastapi import APIRouter

from app.kernel.health import health
from app.kernel.jobs.manager import job_manager
from app.kernel.workflows.manager import workflow_manager

router = APIRouter(prefix="/kernel", tags=["kernel"])


@router.get("/health")
async def kernel_health():
    return health.report()


@router.get("/jobs")
async def jobs():
    return [
        {
            "id": j.id,
            "name": j.name,
            "status": j.status,
        }
        for j in job_manager.all()
    ]


@router.get("/workflows")
async def workflows():
    return workflow_manager.statistics()
