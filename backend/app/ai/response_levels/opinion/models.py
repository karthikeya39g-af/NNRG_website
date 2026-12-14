from dataclasses import dataclass

@dataclass
class OpinionResponse:
    success: bool
    response: str
    latency: float
    category: str
    error: str | None = None
