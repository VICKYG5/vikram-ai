from abc import ABC, abstractmethod


class BasePlugin(ABC):

    name = ""
    description = ""

    @abstractmethod
    async def run(self, **kwargs):
        pass
