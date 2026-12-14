import time
import logging
from typing import AsyncGenerator
from ollama import AsyncClient
from app.core.config import settings

from .models import AgentResponse
from .registry import ToolRegistry
from .planner import AgentPlanner
from .executor import ToolExecutor

logger = logging.getLogger(__name__)

class AIAgent:
    def __init__(self):
        self.client = AsyncClient(host=settings.OLLAMA_BASE_URL)
        self.registry = ToolRegistry()
        self.planner = AgentPlanner(self.client, self.registry)
        self.executor = ToolExecutor(self.registry)

    async def process(self, question: str, history: list[dict]) -> AgentResponse:
        """
        Runs the planner. If a tool is needed, executes it and summarizes the result.
        Returns AgentResponse so the caller knows if it bypassed to the RAG pipeline.
        """
        start_time = time.time()
        
        # 1. Plan
        decision = await self.planner.decide(question)
        
        if not decision.use_tool:
            # Bypass to RAG Pipeline
            return AgentResponse(used_tool=False, response="", latency=time.time() - start_time)
            
        # 2. Execute
        tool_output = self.executor.execute(decision)
        
        # 3. Summarize / Respond
        system_prompt = f"""You are an AI assistant. You just used a tool named '{decision.tool_name}' to answer the user's request.
Tool Output:
{tool_output}

Provide a natural, helpful response to the user incorporating this output. Do NOT expose raw JSON or internal error traces unless necessary. Be concise."""
        
        messages = [
            {"role": "system", "content": system_prompt},
            *history,
            {"role": "user", "content": question},
        ]
        
        try:
            response = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                options={"temperature": 0.2, "num_predict": 120, "num_ctx": 512, "num_thread": 4},
                keep_alive="30m",
            )
            final_text = response["message"]["content"]
            latency = round(time.time() - start_time, 2)
            
            self._log_execution(decision.tool_name, decision.tool_args, latency)
            
            return AgentResponse(
                used_tool=True,
                response=final_text,
                tool_name=decision.tool_name,
                tool_output=tool_output,
                latency=latency
            )
        except Exception as e:
            logger.error(f"Agent Summarize Error: {e}")
            return AgentResponse(
                used_tool=True,
                response="An error occurred while analyzing the tool output.",
                latency=round(time.time() - start_time, 2)
            )

    async def stream_process(self, question: str, history: list[dict]):
        """
        Same as process, but yields the summary stream if a tool was used.
        Returns a boolean indicating if it used a tool.
        """
        decision = await self.planner.decide(question)
        
        if not decision.use_tool:
            # Signal the caller to use the normal RAG pipeline
            yield False
            return
            
        # Signal that a tool was used
        yield True
        
        start_time = time.time()
        tool_output = self.executor.execute(decision)
        
        system_prompt = f"""You are an AI assistant. You just used a tool named '{decision.tool_name}' to answer the user's request.
Tool Output:
{tool_output}

Provide a natural, helpful response to the user incorporating this output. Be concise."""
        
        messages = [
            {"role": "system", "content": system_prompt},
            *history,
            {"role": "user", "content": question},
        ]
        
        try:
            stream = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                stream=True,
                options={"temperature": 0.2, "num_predict": 120, "num_ctx": 512, "num_thread": 4},
                keep_alive="30m",
            )
            
            async for chunk in stream:
                content = chunk["message"]["content"]
                if content:
                    yield content
                    
            self._log_execution(decision.tool_name, decision.tool_args, round(time.time() - start_time, 2))
                    
        except Exception as e:
            logger.error(f"Agent Streaming Error: {e}")
            yield "An error occurred while analyzing the tool output."

    def _log_execution(self, tool_name: str, args: dict, latency: float):
        log_msg = (
            f"\n{'-'*50}\n"
            f"Agent Execution\n"
            f"Selected Tool: {tool_name}\n"
            f"Arguments: {args}\n"
            f"Latency: {latency} sec\n"
            f"{'-'*50}"
        )
        print(log_msg)
        logger.info(log_msg)
