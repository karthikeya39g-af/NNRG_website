import json
import re
from ollama import AsyncClient
from app.core.config import settings
from .models import AgentDecision
from .registry import ToolRegistry

class AgentPlanner:
    """
    Decides whether an external tool is required to answer the query.
    If yes, extracts the tool name and arguments.
    """
    def __init__(self, ollama_client: AsyncClient, registry: ToolRegistry):
        self.client = ollama_client
        self.registry = registry

    async def decide(self, question: str) -> AgentDecision:
        # Fast heuristic check: if no math symbols, numbers, or date keywords, skip LLM call instantly
        q_lower = question.lower()
        has_math = any(char in question for char in ["+", "*", "/", "="]) or re.search(r'\b(calculate|math|multiply|divide|add|subtract)\b', q_lower)
        has_date = any(kw in q_lower for kw in ["today", "date", "current time", "what day", "what time"])
        has_search = any(kw in q_lower for kw in ["search", "google", "find online", "lookup", "web search"])
        
        if not (has_math or has_date or has_search):
            return AgentDecision(use_tool=False)

        schemas = self.registry.get_schemas()
        tool_descriptions = "\n".join([f"- {s['name']}: {s['description']}" for s in schemas])
        
        system_prompt = f"""You are an intelligent router. Decide if the user's question REQUIRES an external tool to answer correctly.
Available tools:
{tool_descriptions}

If no tool is needed, respond with EXACTLY: {{"use_tool": false}}
If a tool is needed, respond with JSON matching this schema:
{{
    "use_tool": true,
    "tool_name": "name_of_tool",
    "tool_args": {{"arg1": "value1"}}
}}

ONLY output valid JSON. No markdown, no explanations."""

        try:
            response = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": question}
                ],
                options={
                    "temperature": 0.0,
                    "num_predict": 50,
                    "num_ctx": 256,
                    "num_thread": 4,
                },
                format="json",  # Force JSON output for reliable parsing
                keep_alive="30m",
            )
            
            raw_text = response["message"]["content"]
            # Clean possible markdown wrap if format=json didn't fully prevent it
            raw_text = re.sub(r'```json\n|\n```', '', raw_text).strip()
            
            decision_data = json.loads(raw_text)
            
            use_tool = decision_data.get("use_tool", False)
            tool_name = decision_data.get("tool_name")
            tool_args = decision_data.get("tool_args", {})
            
            # Validate tool exists
            if use_tool and tool_name not in self.registry.get_tool_names():
                use_tool = False
                
            return AgentDecision(use_tool=use_tool, tool_name=tool_name, tool_args=tool_args)
            
        except Exception as e:
            print(f"Planner Error: {e}")
            # Safe fallback: don't use tool if planner fails
            return AgentDecision(use_tool=False)
