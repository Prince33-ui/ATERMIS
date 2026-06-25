"""
chatbot_engine.py
-----------------
Core engine for the Medical Healthcare Chatbot.
Import this module to integrate with FastAPI or any other backend.

Quick start:
    from chatbot_engine import ChatbotEngine

    engine = ChatbotEngine()
    response = engine.chat("What are the symptoms of diabetes?")
    print(response.answer)
    for src in response.sources:
        print(src.disease, src.content[:80])
"""

from dataclasses import dataclass, field

from rag_pipeline import get_ollama_models, load_rag_chain


@dataclass
class Source:
    source: str
    disease: str
    content: str


@dataclass
class ChatResponse:
    answer: str
    sources: list[Source] = field(default_factory=list)
    model: str = ""


class ChatbotEngine:
    """
    Wraps the RAG pipeline for easy integration with FastAPI or any backend.

    The chain is loaded lazily on the first call to chat(), or you can call
    load() explicitly at startup (recommended for FastAPI lifespan events).

    Example (FastAPI):
        engine = ChatbotEngine()

        @app.on_event("startup")
        async def startup():
            engine.load()

        @app.post("/chat")
        def chat(query: str):
            resp = engine.chat(query)
            return {"answer": resp.answer, "sources": [vars(s) for s in resp.sources]}
    """

    def __init__(self, model_name: str = "medgemma"):
        self.model_name = model_name
        self._chain = None

    def load(self) -> None:
        """Load the RAG chain. Called automatically on the first chat() call."""
        self._chain = load_rag_chain(self.model_name)

    @property
    def is_loaded(self) -> bool:
        return self._chain is not None

    def chat(self, query: str) -> ChatResponse:
        """
        Send a query to the chatbot and return a structured response.

        Args:
            query: The user's medical question.

        Returns:
            ChatResponse with the answer text and retrieved source documents.
        """
        if not self.is_loaded:
            self.load()

        assert self._chain is not None
        result = self._chain.invoke({"query": query})

        sources = []
        for doc in result.get("source_documents", []):
            if isinstance(doc, dict):
                sources.append(Source(
                    source=doc.get("source", "unknown"),
                    disease=doc.get("disease", ""),
                    content=doc.get("content", ""),
                ))
            else:
                sources.append(Source(
                    source=doc.metadata.get("source", "unknown"),
                    disease=doc.metadata.get("disease", ""),
                    content=doc.page_content,
                ))

        return ChatResponse(
            answer=result["result"],
            sources=sources,
            model=self.model_name,
        )

    @staticmethod
    def available_models() -> list[str]:
        """Return locally installed Ollama MedGemma model names."""
        return [m for m in get_ollama_models() if "medgemma" in m]
