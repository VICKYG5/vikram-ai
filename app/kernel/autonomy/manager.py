"""
Autonomy Manager
"""

from app.kernel.autonomy.goal import Goal


class AutonomyManager:

    def __init__(self):
        self._goals = {}

    def create(self, objective):

        goal = Goal(objective=objective)

        self._goals[goal.id] = goal

        return goal

    def get(self, goal_id):
        return self._goals.get(goal_id)

    def all(self):
        return list(self._goals.values())

    def statistics(self):
        return {
            "count": len(self._goals),
        }


autonomy_manager = AutonomyManager()
