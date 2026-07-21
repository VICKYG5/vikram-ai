"""
Kernel Health
"""

from app.agents.router import agent_router
from app.kernel.autonomy.manager import autonomy_manager
from app.kernel.config.feature_flags import flags
from app.kernel.jobs.manager import job_manager
from app.kernel.jobs.worker import worker
from app.kernel.metrics.collector import metrics
from app.kernel.plugins.registry import plugin_registry
from app.kernel.services.registry import service_registry
from app.kernel.storage.memory import memory_storage
from app.kernel.tools.registry import tool_registry
from app.kernel.workflows.manager import workflow_manager


class Health:

    def report(self):

        return {
            "agents": agent_router.statistics(),
            "workflows": workflow_manager.statistics(),
            "plugins": plugin_registry.statistics(),
            "tools": tool_registry.statistics(),
            "services": service_registry.statistics(),
            "jobs": job_manager.statistics(),
            "goals": autonomy_manager.statistics(),
            "running_jobs": worker.running(),
            "storage_keys": len(memory_storage._data),
            "metrics": metrics.get(),
            "features": flags.__dict__,
        }


health = Health()
