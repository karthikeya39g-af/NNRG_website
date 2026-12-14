import inspect
from app.ai.intent import IntentDetector
from app.ai.memory import conversation_memory
from app.rag.pipeline import RAGPipeline
from app.ai.agent.agent import AIAgent
from app.schemas.chat import ChatRequest, ChatResponse


class ChatService:
    def __init__(self):
        self.pipeline = RAGPipeline()
        self.agent = AIAgent()

    async def generate_response(
        self,
        request: ChatRequest,
    ) -> ChatResponse:

        # Latest user message
        question = request.messages[-1].content

        # Session memory
        session_id = request.session_id
        history = conversation_memory.get(session_id)

        # Handle simple intents without RAG
        intent, response = IntentDetector.detect(question)

        if intent != "rag":
            conversation_memory.add(session_id, "user", question)
            conversation_memory.add(session_id, "assistant", response)

            return ChatResponse(
                response=response,
            )

        # 1. Ask the AI Agent (Planner -> Tool Executor)
        agent_result = await self.agent.process(question=question, history=history)

        if agent_result.used_tool:
            answer = agent_result.response
        else:
            # 2. Fallback to 4-Tier RAG Pipeline
            pipeline_result = await self.pipeline.generate(
                question=question,
                history=history,
            )
            answer = pipeline_result.response

        # Save conversation
        conversation_memory.add(session_id, "user", question)
        conversation_memory.add(session_id, "assistant", answer)

        return ChatResponse(
            response=answer,
        )

    async def stream_response(
        self,
        request: ChatRequest,
    ):
        # Latest user message
        question = request.messages[-1].content

        # Session memory
        session_id = request.session_id
        history = conversation_memory.get(session_id)

        # Handle simple intents
        intent, response = IntentDetector.detect(question)

        if intent != "rag":
            conversation_memory.add(session_id, "user", question)
            conversation_memory.add(session_id, "assistant", response)

            yield response
            return

        chunks: list[str] = []

        # 1. Ask the AI Agent Stream
        agent_stream = self.agent.stream_process(question=question, history=history)
        
        # The first item yielded by stream_process is a boolean: True if a tool was used, False if not.
        used_tool = await agent_stream.__anext__()
        
        if used_tool:
            async for token in agent_stream:
                chunks.append(token)
                yield token
        else:
            # 2. Fallback to 4-Tier RAG Pipeline Stream
            async for token in self.pipeline.stream_generate(
                question=question,
                history=history,
            ):
                chunks.append(token)
                yield token

        answer = "".join(chunks)

        # Save conversation
        conversation_memory.add(session_id, "user", question)
        conversation_memory.add(session_id, "assistant", answer)


chat_service = ChatService()