import numpy as np
import pytest

from assistant.chunk import Chunk
from assistant.knowledgebase import KnowledgeBase
from assistant.mock_embedding_model import MockEmbeddingModel
def test_rank_chunks_by_score():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.8, 0.6, 0.0])
    chunk3.embedding = np.array([0.0, 0.0, 1.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3)

    assert [chunk for chunk, score in results] == [chunk1, chunk2, chunk3]
    assert [score for chunk, score in results] == pytest.approx([1.0, 0.8, 0.0])

def test_rank_score_test():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.8, 0.6, 0.0])
    chunk3.embedding = np.array([0.0, 0.0, 1.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=2)

    assert len(results) == 2
    assert [chunk for chunk, score in results] == [chunk1, chunk2]
    assert chunk3 not in [chunk for chunk, score in results]
def test_two_chunks_with_embeddings():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk3.embedding = np.array([0.8, 0.6, 0.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3)

    assert len(results) == 2
    assert [chunk for chunk, score in results] == [chunk1, chunk3]
    assert chunk2 not in [chunk for chunk, score in results]
def test_search_rejects_empty_query():
    knowledge_base = KnowledgeBase()
    mock_model = MockEmbeddingModel(np.array([1.0, 0.0, 0.0]))

    with pytest.raises(ValueError):
        knowledge_base.search_semantic(query="",embedding_model=mock_model,top_k=3)
    with pytest.raises(ValueError):
            knowledge_base.search_semantic(query="zanubir",embedding_model=mock_model,top_k=-1)
    with pytest.raises(ValueError):
            knowledge_base.search_semantic(query="zanubir",embedding_model=mock_model,top_k=True)
def test_chunks_embeddings_rank_minscore():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.0, 0.0, 1.0])
    chunk3.embedding = np.array([0.8, 0.6, 0.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3, min_score=0.5)
    assert len(results) == 2
    assert [chunk for chunk, score in results] == [chunk1, chunk3]
    assert chunk2 not in [chunk for chunk, score in results]
def test_chunks_embeddings_best():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.0, 0.0, 1.0])
    chunk3.embedding = np.array([0.8, 0.6, 0.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3, min_score=0.9)
    assert len(results) == 1
    assert [chunk for chunk, score in results] == [chunk1]
    with pytest.raises(ValueError):
        results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3, min_score=1.1)
    with pytest.raises(ValueError):
        results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=3, min_score=-1.1)
def test_chunks_embeddings_rest():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Chunk 1", "Das Auto fährt auf der Straße.", "Source 1")
    chunk2 = Chunk("Chunk 2", "Ein Fahrzeug bewegt sich auf einer Fahrbahn.", "Source 2")
    chunk3 = Chunk("Chunk 3", "Der Hund schläft im Garten.", "Source 3")
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.0, 0.0, 1.0])
    chunk3.embedding = np.array([0.8, 0.6, 0.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=1, min_score=0.5)
    assert len(results) == 1
    assert [chunk for chunk, score in results] == [chunk1]
    assert chunk2 not in [chunk for chunk, score in results]
    assert chunk3 not in [chunk for chunk, score in results]
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model,top_k=3,min_score=1)
    assert len(results) == 1
    assert results[0][0] == chunk1

                            