from assistant.chunk import Chunk
from assistant.embedding import EmbeddingModel
import numpy as np

def search_semantic(self, query: str, embedding_model: EmbeddingModel, top_k: int = 3):
        """Searches for chunks that are semantically similar to the query string."""
        if not query or not query.strip():
            raise ValueError("Query must not be empty.")
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
            raise ValueError("top_k must be a positive integer.")
        query_embedding = embedding_model.get_embedding(query)
        results = []
        for chunk in self.chunks:
            if chunk.embedding is not None:
                score = np.dot(query_embedding, chunk.embedding)
                results.append((chunk, score))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]