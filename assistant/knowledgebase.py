from assistant.document import Document
from assistant.chunk import Chunk
from assistant.chunk_document import chunk_document
from assistant.embedding import EmbeddingModel
import numpy as np
class KnowledgeBase:
    def __init__(self):
        self.documents = []
        self.chunks = []
    def add_chunk(self, chunk: Chunk):
        self.chunks.append(chunk)
    def add_chunks(self, chunks: list[Chunk]):
        self.chunks.extend(chunks)
    def add_document(self, document: Document):
        self.documents.append(document)
    
    def add_document_with_chunks(
        self,
        document,
        chunk_size: int = 1200,
        max_chars: int | None = None,
        overlap: int = 150,
    ):
        chunks = chunk_document(
            document=document,
            chunk_size=chunk_size,
            max_chars=max_chars,
            overlap=overlap,
        )

        self.add_document(document)
        self.add_chunks(chunks)

        return chunks

    def get_documents(self):
        return self.documents.copy()
    def get_chunks(self):
        return self.chunks.copy()
    def search_documents(self, query: str):
        """Searches for documents that contain the query string in their content."""
        results = []
        for document in self.documents:
            if document.contains(query):
                results.append(document)
        return results
    def search_chunks(self, query: str) -> list[Chunk]:
        """Searches for chunks that contain the query string in their content."""
        results = []
        for chunk in self.chunks:
            if chunk.contains(query):
                results.append(chunk)
        return results
    def search_semantic(self, query: str, embedding_model: EmbeddingModel, top_k: int = 3, min_score: float=0.0)-> list[tuple[Chunk, float]]:
        """Searches for chunks that are semantically similar to the query string with lower bound."""
        if not query or not query.strip():
            raise ValueError("Query must not be empty.")
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
            raise ValueError("top_k must be a positive integer.")
        if not isinstance(min_score, (int, float)) or isinstance(min_score, bool):
            raise ValueError("min_score must be a number.")
        if not -1.0 <= min_score <= 1.0:
            raise ValueError("min_score must be between -1.0 and 1.0.")
        query_embedding = embedding_model.get_embedding(query)
        results = []
        for chunk in self.chunks:
            if chunk.embedding is not None:
                score = float(np.dot(query_embedding, chunk.embedding))
                if score>=min_score:
                    results.append((chunk, score))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]