from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def chat(self, messages: list, **kwargs):
        pass

    async def generate(self, messages: list, tools=None, **kwargs):
        return await self.chat(
            messages,
            tools=tools,
            **kwargs,
        )

    @abstractmethod
    async def health(self):
        pass
