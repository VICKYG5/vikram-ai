from app.kernel.workflows.chat import ChatWorkflow
from app.kernel.workflows.agent import AgentWorkflow


class WorkflowRegistry:

    def __init__(self):
        self._workflows = {}

    def register(self, workflow):
        self._workflows[workflow.name] = workflow

    def get(self, name):
        return self._workflows[name]

    def names(self):
        return sorted(self._workflows.keys())


registry = WorkflowRegistry()

registry.register(ChatWorkflow())
registry.register(AgentWorkflow())
