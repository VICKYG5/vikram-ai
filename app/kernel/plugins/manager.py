"""
Plugin Manager
"""

from app.kernel.plugins.registry import plugin_registry


class PluginManager:

    async def execute(self, name, task, context):

        plugin = plugin_registry.get(name)

        if plugin is None:
            return None

        return await plugin.execute(task, context)


plugin_manager = PluginManager()
