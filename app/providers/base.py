from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def chat(self, messages: list, **kwargs):
        """Return AI response."""
        pass

    @abstractmethod
    async def health(self):
        """Check provider health."""
        pass
