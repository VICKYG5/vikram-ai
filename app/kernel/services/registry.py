"""
Service Registry
"""

class ServiceRegistry:

    def __init__(self):
        self._services = {}

    def register(self, service):
        self._services[service.name] = service

    def unregister(self, name):
        self._services.pop(name, None)

    def get(self, name):
        return self._services.get(name)

    async def start_all(self):
        for service in self._services.values():
            await service.start()

    async def stop_all(self):
        for service in self._services.values():
            await service.stop()

    def statistics(self):
        return {
            "count": len(self._services),
            "services": sorted(self._services.keys()),
        }


service_registry = ServiceRegistry()
