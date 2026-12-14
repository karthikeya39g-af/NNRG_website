from datetime import datetime
from .base import BaseTool

class DateTimeTool(BaseTool):
    name = "datetime"
    description = "Returns the current real-world date, time, and day of the week."

    def execute(self, **kwargs) -> str:
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%I:%M %p")
        day_str = now.strftime("%A")
        
        return f"Today is {day_str}, {date_str}. The current time is {time_str}."
        
    @classmethod
    def schema(cls) -> dict:
        return {
            "name": cls.name,
            "description": cls.description,
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
