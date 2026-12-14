from dataclasses import dataclass

@dataclass
class FallbackResponse:
    success: bool
    response: str
    latency: float
    category: str
    suggestion: str
    error: str | None = None
