class AutonomousPlanner:

    async def decide(self, task):

        return task.metadata.get("capability", "chat")


planner = AutonomousPlanner()
