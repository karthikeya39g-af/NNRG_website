import time
import logging
from typing import AsyncGenerator

from ollama import AsyncClient
from app.core.config import settings

from .models import OpinionResponse
from .opinion_prompt import build_opinion_prompt
from .recommendation_engine import RecommendationEngine

logger = logging.getLogger(__name__)

class OpinionHandler:
    def __init__(self, ollama_client: AsyncClient):
        self.client = ollama_client
        self.engine = RecommendationEngine()

    async def generate(
        self, 
        question: str, 
        history: list[dict], 
        category: str
    ) -> OpinionResponse:
        start_time = time.time()
        
        try:
            # 1. Prepare context via Engine
            engine_context = self.engine.prepare_context(question, history, category)
            
            # 2. Build Prompt
            system_prompt = build_opinion_prompt(engine_context)
            
            messages = [
                {"role": "system", "content": system_prompt},
                *history,
                {"role": "user", "content": question},
            ]
            
            # 3. Call Ollama (optimized for reasoning)
            response = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                options={
                    "temperature": 0.0,
                    "num_predict": 30,
                    "num_ctx": 384,
                    "num_thread": 6,
                },
                keep_alive="30m",
            )
            
            latency = round(time.time() - start_time, 2)
            final_text = response["message"]["content"]
            
            self._log_response(category, latency)
            
            return OpinionResponse(
                success=True,
                response=final_text,
                latency=latency,
                category=category
            )
            
        except Exception as e:
            logger.error(f"OpinionHandler Error: {e}", exc_info=True)
            return OpinionResponse(
                success=False,
                response="An internal error occurred while generating a recommendation.",
                latency=round(time.time() - start_time, 2),
                category=category,
                error=str(e)
            )

    async def stream_generate(
        self, 
        question: str, 
        history: list[dict], 
        category: str
    ) -> AsyncGenerator[str, None]:
        
        start_time = time.time()
        
        try:
            engine_context = self.engine.prepare_context(question, history, category)
            system_prompt = build_opinion_prompt(engine_context)
            
            messages = [
                {"role": "system", "content": system_prompt},
                *history,
                {"role": "user", "content": question},
            ]
            
            stream = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                stream=True,
                options={
                    "temperature": 0.0,
                    "num_predict": 30,
                    "num_ctx": 384,
                    "num_thread": 6,
                },
                keep_alive="30m",
            )
            
            async for chunk in stream:
                content = chunk["message"]["content"]
                if content:
                    yield content
                    
            latency = round(time.time() - start_time, 2)
            self._log_response(category, latency)
            
        except Exception as e:
            logger.error(f"OpinionHandler Streaming Error: {e}", exc_info=True)
            yield "An internal error occurred while generating a recommendation."

    def _log_response(self, category: str, latency: float):
        log_msg = (
            f"\n{'-'*50}\n"
            f"Response Level: Opinion\n"
            f"Category: Recommendation\n"
            f"Intent: {category}\n"
            f"Latency: {latency} sec\n"
            f"{'-'*50}"
        )
        print(log_msg)
        logger.info(log_msg)
