from assistant.knowledgebase import KnowledgeBase
from assistant.embedding import EmbeddingModel
from assistant.build_context import build_context
from assistant.llm_factory import create_llm
   
from typing import Protocol


class LLM(Protocol):
    def generate_response(self, prompt: str) -> str:
        """Generate a response for the supplied prompt."""
        ...


class RAG:
    def __init__(
        self,
        knowledge_base: KnowledgeBase | None = None,
        embedding_model: EmbeddingModel | None = None,
        llm: LLM | None = None,
    ):
        self.knowledge_base = (knowledge_base if knowledge_base is not None else KnowledgeBase())
        self.embedding_model = (embedding_model if embedding_model is not None else EmbeddingModel())
        self.llm = llm if llm is not None else create_llm()
    def answer(self, query: str, top_k: int = 3) -> str:
        answer, _ = self.answer_with_sources(query, top_k)
        return answer
    def answer_with_sources(self, query: str, top_k: int = 3) -> tuple[str, list]:
        if not query or not query.strip():
            raise ValueError("Query must not be empty.")

        results = self.knowledge_base.search_semantic(
            query=query,
            embedding_model=self.embedding_model,
            top_k=top_k,
        )

        context = build_context(results)

        prompt = (
            "Beantworte die Frage ausschließlich anhand des bereitgestellten "
            "Kontexts. Falls der Kontext keine Antwort enthält, sage das.\n\n"
            f"Kontext:\n{context}\n\n"
            f"Frage:\n{query}"
        )

        answer = self.llm.generate_response(prompt)

        return answer, results
