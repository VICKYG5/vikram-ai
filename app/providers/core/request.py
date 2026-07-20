from dataclasses import dataclass, field


@dataclass
class ProviderRequest:

    prompt: str

    system: str = ""

    temperature: float = 0.7

    max_tokens: int = 2048

    metadata: dict = field(default_factory=dict)
