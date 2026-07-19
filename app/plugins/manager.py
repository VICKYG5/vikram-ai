class PluginManager:

    def __init__(self):
        self.plugins = {}

    def register(self, plugin):
        self.plugins[plugin.name] = plugin

    def get(self, name):
        return self.plugins.get(name)

    def all(self):
        return list(self.plugins.keys())


plugin_manager = PluginManager()
