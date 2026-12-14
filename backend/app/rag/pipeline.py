import time

from ollama import AsyncClient

from app.core.config import settings
from app.rag.retriever import Retriever
from app.ai.response_levels.knowledge import KnowledgeHandler
from app.ai.response_levels.knowledge.models import KnowledgeResponse
from app.ai.response_levels.general import GeneralHandler, GeneralClassifier
from app.ai.response_levels.opinion import OpinionHandler, OpinionClassifier
from app.ai.response_levels.fallback import FallbackHandler, OfficialDetector


class RAGPipeline:
    def __init__(self) -> None:
        self.retriever = Retriever()
        self.client = AsyncClient(
            host=settings.OLLAMA_BASE_URL,
        )
        self.knowledge_handler = KnowledgeHandler(self.client)
        self.general_handler = GeneralHandler(self.client)
        self.opinion_handler = OpinionHandler(self.client)
        self.fallback_handler = FallbackHandler(self.client)

    async def warmup(self) -> None:
        """Pre-warm the Ollama model, SentenceTransformer embeddings, and ChromaDB vector search."""
        try:
            warmup_start = time.time()
            # ponytail: pre-warm ChromaDB vector index and embedding model to eliminate cold-start delay
            self.retriever.retrieve("NNRG campus admissions", top_k=1)
            await self.client.chat(
                model=settings.OLLAMA_MODEL,
                messages=[{"role": "user", "content": "hi"}],
                options={"num_predict": 1, "num_ctx": 384, "num_thread": 6},
                keep_alive="30m",
            )
            print(f"🔥 Model & Vector DB warmed up in {time.time() - warmup_start:.2f}s")
        except Exception as e:
            print(f"⚠️ Warmup failed: {e}")

    async def generate(
        self,
        question: str,
        history: list[dict] | None = None,
    ):
        history = (history or [])[-2:]

        # 1. Retrieve relevant documents once
        retrieve_start = time.time()
        documents = self.retriever.retrieve(question, top_k=3)
        print(f"📚 Retrieval: {time.time() - retrieve_start:.2f}s")

        # 2. Try Level 1: Knowledge Base Response
        knowledge_response = await self.knowledge_handler.generate(
            question=question,
            history=history,
            documents=documents
        )

        # Configurable confidence threshold
        if knowledge_response.confidence >= 0.5:
            return knowledge_response

        # 3. Fallback to Level 2: General Knowledge
        is_general, gen_category = GeneralClassifier.classify(question)
        if is_general:
            return await self.general_handler.generate(
                question=question,
                history=history,
                category=gen_category
            )
            
        # 4. Fallback to Level 3: Opinion & Recommendation
        is_opinion, op_category = OpinionClassifier.classify(question)
        if is_opinion:
            return await self.opinion_handler.generate(
                question=question,
                history=history,
                category=op_category
            )
            
        # 5. Fallback to Level 4: Intelligent Official Fallback
        is_official, off_category = OfficialDetector.detect(question)
        if is_official:
            return await self.fallback_handler.generate(
                question=question,
                history=history,
                category=off_category
            )
            
        # 6. Final Hard Fallback (If completely unknown)
        knowledge_response.response = "I couldn't find any relevant information regarding your query, and I'm not sure how to answer that."
        return knowledge_response

    async def stream_generate(
        self,
        question: str,
        history: list[dict] | None = None,
    ):
        history = (history or [])[-2:]

        # 1. Retrieve relevant documents once
        retrieve_start = time.time()
        documents = self.retriever.retrieve(question, top_k=3)
        print(f"📚 Retrieval: {time.time() - retrieve_start:.2f}s")

        # To route properly during streaming, we need to quickly build context and check confidence first
        context = self.knowledge_handler.context_builder.build(documents)
        confidence = self.knowledge_handler.confidence_calc.calculate(documents, context)

        if confidence >= 0.5:
            # Route to Level 1 Stream
            async for token in self.knowledge_handler.stream_generate(
                question=question,
                history=history,
                documents=documents,
                context=context,
                confidence=confidence
            ):
                yield token
            return

        # Route to Level 2 Stream if classified as general
        is_general, gen_category = GeneralClassifier.classify(question)
        if is_general:
            async for token in self.general_handler.stream_generate(
                question=question,
                history=history,
                category=gen_category
            ):
                yield token
            return
            
        # Route to Level 3 Stream if classified as opinion/recommendation
        is_opinion, op_category = OpinionClassifier.classify(question)
        if is_opinion:
            async for token in self.opinion_handler.stream_generate(
                question=question,
                history=history,
                category=op_category
            ):
                yield token
            return

        # Route to Level 4 Stream if classified as missing official info
        is_official, off_category = OfficialDetector.detect(question)
        if is_official:
            async for token in self.fallback_handler.stream_generate(
                question=question,
                history=history,
                category=off_category
            ):
                yield token
            return

        # Final Hard Fallback Stream
        yield "I couldn't find any relevant information regarding your query, and I'm not sure how to answer that."