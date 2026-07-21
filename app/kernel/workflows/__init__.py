from app.kernel.workflows.registry import workflow_registry
from app.kernel.workflows.chat import ChatWorkflow
from app.kernel.workflows.terminal import TerminalWorkflow

workflow_registry.register(ChatWorkflow())
workflow_registry.register(TerminalWorkflow())
