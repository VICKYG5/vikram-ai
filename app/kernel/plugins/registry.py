"""
Plugin Registry
"""

class PluginRegistry:

    def __init__(self):
        self._plugins = {}

    def register(self, plugin):
        self._plugins[plugin.name] = plugin

    def unregister(self, name):
        self._plugins.pop(name, None)

    def get(self, name):
        return self._plugins.get(name)

    def names(self):
        return sorted(self._plugins.keys())

    def statistics(self):
        return {
            "count": len(self._plugins),
            "plugins": self.names(),
        }


plugin_registry = PluginRegistry()
