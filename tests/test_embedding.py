import pytest
import numpy as np
from assistant.embedding import EmbeddingModel
def test_get_embedding():
    embedding_model = EmbeddingModel()
    embedding = embedding_model.get_embedding("Das Fahrzeug fährt auf der Straße.")    
    assert isinstance(embedding, np.ndarray)
    assert embedding.shape == (384,)
    assert np.linalg.norm(embedding) == pytest.approx(1.0, rel=1e-5)

def test_embed_chunk():
    from assistant.chunk import Chunk
    embedding_model = EmbeddingModel()
    chunk = Chunk(content="Das Fahrzeug fährt auf der Straße.", document_title="Test Document", source="self")
    embedding_model.embed_chunk(chunk)
    assert isinstance(chunk.embedding, np.ndarray)
    assert chunk.embedding.shape == (384,)
    assert np.linalg.norm(chunk.embedding) == pytest.approx(1.0, rel=1e-5)