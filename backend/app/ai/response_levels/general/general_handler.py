import time
import logging
from typing import AsyncGenerator

from ollama import AsyncClient
from app.core.config import settings

from .models import GeneralResponse
from .general_prompt import build_general_prompt

logger = logging.getLogger(__name__)

class GeneralHandler:
    def __init__(self, ollama_client: AsyncClient):
        self.client = ollama_client

    async def generate(
        self, 
        question: str, 
        history: list[dict], 
        category: str
    ) -> GeneralResponse:
        start_time = time.time()
        
        try:
            # 1. Build Prompt
            system_prompt = build_general_prompt(category)
            
            messages = [
                {"role": "system", "content": system_prompt},
                *history,
                {"role": "user", "content": question},
            ]
            
            # 2. Call Ollama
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
            
            return GeneralResponse(
                success=True,
                response=final_text,
                latency=latency,
                category=category
            )
            
        except Exception as e:
            logger.error(f"GeneralHandler Error: {e}", exc_info=True)
            return GeneralResponse(
                success=False,
                response="An internal error occurred while generating an educational response.",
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
            system_prompt = build_general_prompt(category)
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
            logger.error(f"GeneralHandler Streaming Error: {e}", exc_info=True)
            yield "An internal error occurred while generating an educational response."

    def _log_response(self, category: str, latency: float):
        log_msg = (
            f"\n{'-'*50}\n"
            f"General Knowledge Response\n"
            f"Category: {category}\n"
            f"Latency: {latency} sec\n"
            f"{'-'*50}"
        )
        print(log_msg)
        logger.info(log_msg)
