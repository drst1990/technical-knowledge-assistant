
from assistant.rag import RAG


def run_pipeline(rag: RAG, query: str, top_k: int = 3) -> str:
    """
    Executes the RAG pipeline for a given query.

    Args:
        rag: Configured RAG instance.
        query: User question.
        top_k: Number of relevant chunks to retrieve.

    Returns:
        Generated answer.
    """
    return rag.answer(query=query, top_k=top_k)
