from dataclasses import dataclass
from typing import Any

@dataclass
class KnowledgeResponse:
    success: bool
    confidence: float
    response: str
    used_documents: int
    latency: float
    error: str | None = None

@dataclass
class ContextResult:
    text: str
    chunk_count: int
    is_complete: bool
