import time
import logging
from typing import AsyncGenerator

from ollama import AsyncClient
from app.core.config import settings

from .models import FallbackResponse
from .fallback_prompt import build_fallback_prompt
from .suggestion_engine import SuggestionEngine

logger = logging.getLogger(__name__)

class FallbackHandler:
    def __init__(self, ollama_client: AsyncClient):
        self.client = ollama_client

    async def generate(
        self, 
        question: str, 
        history: list[dict], 
        category: str
    ) -> FallbackResponse:
        start_time = time.time()
        
        try:
            # 1. Get Suggestion
            suggestion = SuggestionEngine.generate_suggestion(category)
            
            # 2. Build Prompt
            system_prompt = build_fallback_prompt(category, suggestion)
            
            messages = [
                {"role": "system", "content": system_prompt},
                *history,
                {"role": "user", "content": question},
            ]
            
            # 3. Call Ollama (optimized for strict instruction following)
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
            
            self._log_response(category, suggestion, latency)
            
            return FallbackResponse(
                success=True,
                response=final_text,
                latency=latency,
                category=category,
                suggestion=suggestion
            )
            
        except Exception as e:
            logger.error(f"FallbackHandler Error: {e}", exc_info=True)
            return FallbackResponse(
                success=False,
                response="I'm sorry, I couldn't find verified official information, and I'm currently experiencing an internal error while trying to suggest an alternative.",
                latency=round(time.time() - start_time, 2),
                category=category,
                suggestion="Error",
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
            suggestion = SuggestionEngine.generate_suggestion(category)
            system_prompt = build_fallback_prompt(category, suggestion)
            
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
            self._log_response(category, suggestion, latency)
            
        except Exception as e:
            logger.error(f"FallbackHandler Streaming Error: {e}", exc_info=True)
            yield "I'm sorry, I couldn't find verified official information, and I'm currently experiencing an internal error."

    def _log_response(self, category: str, suggestion: str, latency: float):
        log_msg = (
            f"\n{'-'*50}\n"
            f"Response Level: Fallback\n"
            f"Detected Category: {category}\n"
            f"Suggestion Generated: {suggestion}\n"
            f"Latency: {latency} sec\n"
            f"{'-'*50}"
        )
        print(log_msg)
        logger.info(log_msg)
