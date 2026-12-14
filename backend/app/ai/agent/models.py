from dataclasses import dataclass
from typing import Any, Dict

@dataclass
class AgentDecision:
    use_tool: bool
    tool_name: str | None = None
    tool_args: Dict[str, Any] | None = None

@dataclass
class AgentResponse:
    used_tool: bool
    response: str
    tool_name: str | None = None
    tool_output: str | None = None
    latency: float = 0.0
