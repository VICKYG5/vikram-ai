"""
Workflow Registry
"""

class WorkflowRegistry:

    def __init__(self):
        self._workflows = {}

    def register(self, workflow):
        self._workflows[workflow.name] = workflow

    def get(self, name):
        return self._workflows.get(name)

    def names(self):
        return sorted(self._workflows.keys())

    def statistics(self):
        return {
            "count": len(self._workflows),
            "workflows": self.names(),
        }


workflow_registry = WorkflowRegistry()
