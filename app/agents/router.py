"""
Agent Router
"""

from app.agents.base import Agent


class AgentRouter:

    def __init__(self):
        self._agents = {}

    def register(self, agent: Agent):
        self._agents[agent.name] = agent

    def unregister(self, name):
        self._agents.pop(name, None)

    def exists(self, name):
        return name in self._agents

    def get(self, name):
        return self._agents.get(name)

    def names(self):
        return sorted(self._agents.keys())

    def statistics(self):
        return {
            "count": len(self._agents),
            "agents": self.names(),
        }


agent_router = AgentRouter()
