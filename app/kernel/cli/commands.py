"""
Kernel CLI Commands
"""

from app.kernel.health import health
from app.kernel.jobs.manager import job_manager
from app.kernel.workflows.manager import workflow_manager
from app.providers.router.router import provider_router


def status():
    return {
        "provider": provider_router.status(),
        "health": health.report(),
    }


def jobs():
    return job_manager.statistics()


def workflows():
    return workflow_manager.statistics()


COMMANDS = {
    "status": status,
    "jobs": jobs,
    "workflows": workflows,
}
