from abc import ABC, abstractmethod


class AIProvider(ABC):
    @abstractmethod
    async def chat(self, message: str) -> str:
        """Generate a response from the AI provider."""
        raise NotImplementedError
