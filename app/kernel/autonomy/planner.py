"""
Autonomous Planner
"""

from app.kernel.autonomy.manager import autonomy_manager


class AutonomousPlanner:

    def plan(self, objective):

        return autonomy_manager.create(objective)


planner = AutonomousPlanner()
