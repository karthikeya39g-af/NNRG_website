import logging
from typing import Any
from .models import AgentDecision
from .registry import ToolRegistry

logger = logging.getLogger(__name__)

class ToolExecutor:
    """
    Safely executes the requested tool.
    """
    def __init__(self, registry: ToolRegistry):
        self.registry = registry
        
    def execute(self, decision: AgentDecision) -> str:
        if not decision.tool_name:
            return "Error: No tool name provided."
            
        tool = self.registry.get_tool(decision.tool_name)
        if not tool:
            return f"Error: Tool '{decision.tool_name}' not found."
            
        args = decision.tool_args or {}
        
        try:
            result = tool.execute(**args)
            return str(result)
        except Exception as e:
            logger.error(f"Error executing tool {decision.tool_name}: {e}")
            return f"Error executing tool: {str(e)}"
