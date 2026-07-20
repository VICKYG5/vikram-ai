from dataclasses import dataclass, field


@dataclass
class ProviderResponse:

    text: str

    model: str = ""

    usage: dict = field(default_factory=dict)

    metadata: dict = field(default_factory=dict)
