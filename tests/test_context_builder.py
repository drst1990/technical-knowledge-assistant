from assistant.chunk import Chunk
from assistant.knowledgebase import KnowledgeBase
from assistant.mock_embedding_model import MockEmbeddingModel
from assistant.build_context import build_context
import numpy as np
def test_chunk_format():
    knowledge_base = KnowledgeBase()
    chunk1 = Chunk("Das Auto fährt auf der Straße.","Titel1", "Source1.txt",embedding=None)
    chunk2 = Chunk("Ein Fahrzeug bewegt sich auf einer Fahrbahn.","Titel2", "Source2.pdf",embedding=None)
    chunk3 = Chunk("Der Hund schläft im Garten.","Titel3", "Source3.docx",embedding=None)
    chunk1.embedding = np.array([1.0, 0.0, 0.0])
    chunk2.embedding = np.array([0.8, 0.6, 0.0])
    chunk3.embedding = np.array([0.0, 0.0, 1.0])
    knowledge_base.add_chunks([chunk1, chunk2, chunk3])
    query_embedding = np.array([1.0, 0.0, 0.0])
    mock_model = MockEmbeddingModel(query_embedding)
    results = knowledge_base.search_semantic("Womit kann man auf einer Straße fahren?", embedding_model=mock_model, top_k=2)
    context = build_context(results)
    assert context.startswith("Quelle 1\nÄhnlichkeitsscore: 1.000")
def test_multiple_chunks():
    chunk1 = Chunk("Das Auto fährt auf der Straße.","Titel1", "Source1.txt",embedding=None)
    chunk2 = Chunk("Ein Fahrzeug bewegt sich auf einer Fahrbahn.","Titel2", "Source2.pdf",embedding=None)
    results = []
    results.append((chunk1, 1.0))
    results.append((chunk2, 0.8))
    context = build_context(results)
    assert "Das Auto fährt auf der Straße." in context
    assert "Ein Fahrzeug bewegt sich auf einer Fahrbahn." in context
def test_empty():
    results = []
    context = build_context(results)

    assert context == ""
    


