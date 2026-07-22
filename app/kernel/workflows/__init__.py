from app.kernel.workflows.registry import workflow_registry

from app.kernel.workflows.browser import BrowserWorkflow
from app.kernel.workflows.chat import ChatWorkflow
from app.kernel.workflows.coding import CodingWorkflow
from app.kernel.workflows.terminal import TerminalWorkflow

workflow_registry.register(ChatWorkflow())
workflow_registry.register(TerminalWorkflow())
workflow_registry.register(BrowserWorkflow())
workflow_registry.register(CodingWorkflow())
