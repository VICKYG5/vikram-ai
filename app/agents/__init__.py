from app.agents.router import agent_router
from app.agents.chat_agent import ChatAgent
from app.agents.terminal_agent import TerminalAgent
from app.agents.browser_agent import BrowserAgent
from app.agents.coding_agent import CodingAgent

agent_router.register(ChatAgent())
agent_router.register(TerminalAgent())
agent_router.register(BrowserAgent())
agent_router.register(CodingAgent())
