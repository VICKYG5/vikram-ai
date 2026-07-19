class ProviderManager:
    def __init__(self):
        self.providers = {}
        self.active_provider = None

    def register(self, provider):
        self.providers[provider.name] = provider

    def exists(self, name):
        return name in self.providers

    def set_active(self, name):
        if name not in self.providers:
            raise ValueError(f"Provider '{name}' not found")

        self.active_provider = name

    def get_active(self):
        if self.active_provider is None:
            raise RuntimeError("No active provider selected")

        return self.providers[self.active_provider]

    def remove(self, name):
        self.providers.pop(name, None)

        if self.active_provider == name:
            self.active_provider = None

    def list(self):
        return list(self.providers.keys())

    def status(self):
        return {
            "active": self.active_provider,
            "registered": self.list(),
            "count": len(self.providers),
        }


provider_manager = ProviderManager()
