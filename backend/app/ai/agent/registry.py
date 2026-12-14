from typing import Dict, Type
from app.tools.base import BaseTool
from app.tools.calculator import CalculatorTool
from app.tools.datetime_tool import DateTimeTool
from app.tools.search import WebSearchTool

class ToolRegistry:
    """
    Maintains a list of available tools.
    """
    def __init__(self):
        self._tools: Dict[str, Type[BaseTool]] = {
            "calculator": CalculatorTool,
            "datetime": DateTimeTool,
            "web_search": WebSearchTool
        }
        
    def get_tool(self, name: str) -> BaseTool | None:
        tool_cls = self._tools.get(name)
        if tool_cls:
            return tool_cls()
        return None
        
    def get_schemas(self) -> list[dict]:
        return [tool_cls.schema() for tool_cls in self._tools.values()]
        
    def get_tool_names(self) -> list[str]:
        return list(self._tools.keys())
