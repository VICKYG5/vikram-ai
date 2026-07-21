"""
Task Router
"""

class TaskRouter:

    def route(self, task):

        capability = task.metadata.get("capability", "chat")

        return capability


task_router = TaskRouter()
