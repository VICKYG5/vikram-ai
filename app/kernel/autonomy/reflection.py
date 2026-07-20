class ReflectionEngine:

    async def review(self, task, result):

        return {
            "success": result.success,
            "capability": result.capability,
            "task": task.id,
        }


reflection = ReflectionEngine()
