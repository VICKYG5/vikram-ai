from app.agents.router import agent_router
from app.agents.chat_agent import ChatAgent

agent_router.register(ChatAgent())
