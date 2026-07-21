"""
Agent Router
"""

from app.agents.base import Agent


class AgentRouter:

    def __init__(self):
        self._agents = {}

    def register(self, agent: Agent):
        self._agents[agent.name] = agent

    def get(self, name):
        return self._agents.get(name)

    def names(self):
        return sorted(self._agents.keys())


agent_router = AgentRouter()
