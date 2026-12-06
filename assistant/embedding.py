from sentence_transformers import SentenceTransformer
from assistant.chunk import Chunk


class EmbeddingModel:
    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

    def get_embedding(self, text: str):
        return self.model.encode(text, normalize_embeddings=True)

    def embed_chunk(self, chunk: Chunk) -> None:
        """Generates and assigns an embedding to the given Chunk."""
        chunk.embedding = self.get_embedding(chunk.content)