from dataclasses import dataclass

@dataclass
class GeneralResponse:
    success: bool
    response: str
    latency: float
    category: str
    error: str | None = None
