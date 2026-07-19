from app.plugins.manager import plugin_manager

from app.plugins.calculator import CalculatorPlugin
from app.plugins.time_plugin import TimePlugin
from app.plugins.web_search import WebSearchPlugin

plugin_manager.register(CalculatorPlugin())
plugin_manager.register(TimePlugin())
plugin_manager.register(WebSearchPlugin())
