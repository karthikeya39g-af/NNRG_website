import time
import logging
from typing import AsyncGenerator, Tuple

from ollama import AsyncClient
from app.core.config import settings

from .models import KnowledgeResponse, ContextResult
from .context_builder import ContextBuilder
from .confidence import ConfidenceCalculator
from .knowledge_prompt import build_knowledge_prompt

logger = logging.getLogger(__name__)

class KnowledgeHandler:
    def __init__(self, ollama_client: AsyncClient):
        self.client = ollama_client
        self.context_builder = ContextBuilder(max_tokens=180)
        self.confidence_calc = ConfidenceCalculator()

    async def generate(
        self, 
        question: str, 
        history: list[dict], 
        documents: list[dict]
    ) -> KnowledgeResponse:
        start_time = time.time()
        
        try:
            # 1. Build optimized context
            context = self.context_builder.build(documents)
            
            # 2. Calculate confidence
            confidence = self.confidence_calc.calculate(documents, context)
            
            if confidence == 0.0 or not context.text:
                return KnowledgeResponse(
                    success=False,
                    confidence=0.0,
                    response="I don't have enough information in my knowledge base to answer that.",
                    used_documents=0,
                    latency=round(time.time() - start_time, 2)
                )

            # 3. Build Prompt
            system_prompt = build_knowledge_prompt(context.text)
            
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ]
            
            total_chars = sum(len(m["content"]) for m in messages)

            # 4. Call Ollama
            response = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                options={
                    "temperature": 0.0,
                    "num_predict": 90,
                    "num_ctx": 512,
                    "num_thread": 4,
                },
                keep_alive="30m",
            )
            
            latency = round(time.time() - start_time, 2)
            final_text = response["message"]["content"]
            
            # Logging
            self._log_response(confidence, context.chunk_count, total_chars // 4, latency)
            
            return KnowledgeResponse(
                success=True,
                confidence=confidence,
                response=final_text,
                used_documents=context.chunk_count,
                latency=latency
            )
            
        except Exception as e:
            logger.error(f"KnowledgeHandler Error: {e}", exc_info=True)
            return KnowledgeResponse(
                success=False,
                confidence=0.0,
                response="An internal error occurred while processing the knowledge base.",
                used_documents=0,
                latency=round(time.time() - start_time, 2),
                error=str(e)
            )

    async def stream_generate(
        self, 
        question: str, 
        history: list[dict], 
        documents: list[dict],
        context: ContextResult | None = None,
        confidence: float | None = None
    ) -> AsyncGenerator[str, None]:
        
        start_time = time.time()
        
        try:
            if context is None:
                context = self.context_builder.build(documents)
            if confidence is None:
                confidence = self.confidence_calc.calculate(documents, context)
            
            if confidence == 0.0 or not context.text:
                yield "I don't have enough information in my knowledge base to answer that."
                return

            system_prompt = build_knowledge_prompt(context.text)
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ]
            
            total_chars = sum(len(m["content"]) for m in messages)
            
            stream = await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=messages,
                stream=True,
                options={
                    "temperature": 0.0,
                    "num_predict": 90,
                    "num_ctx": 512,
                    "num_thread": 4,
                },
                keep_alive="30m",
            )
            
            async for chunk in stream:
                content = chunk["message"]["content"]
                if content:
                    yield content
                    
            latency = round(time.time() - start_time, 2)
            self._log_response(confidence, context.chunk_count, total_chars // 4, latency)
            
        except Exception as e:
            logger.error(f"KnowledgeHandler Streaming Error: {e}", exc_info=True)
            yield "An internal error occurred while connecting to the knowledge base."

    def _log_response(self, confidence: float, docs: int, tokens: int, latency: float):
        log_msg = (
            f"\n{'-'*50}\n"
            f"Knowledge Response\n"
            f"Confidence: {confidence}\n"
            f"Documents Used: {docs}\n"
            f"Prompt Tokens: ~{tokens}\n"
            f"Latency: {latency} sec\n"
            f"{'-'*50}"
        )
        print(log_msg)
        logger.info(log_msg)
