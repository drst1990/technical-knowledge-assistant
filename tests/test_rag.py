from assistant.fake_llm import FakeLLM
from assistant.rag import RAG
from assistant.knowledgebase import KnowledgeBase
from assistant.embedding import EmbeddingModel
import pytest

def test_attributes():
    llm = FakeLLM()
    knowledge_base = KnowledgeBase()
    embedding_model = EmbeddingModel()
    rag = RAG(knowledge_base, embedding_model, llm)
    assert rag.llm is llm
    assert rag.knowledge_base is knowledge_base
    assert rag.embedding_model is embedding_model
def test_plain():
    rag = RAG()
    assert isinstance(rag.llm, FakeLLM)
    assert isinstance(rag.knowledge_base, KnowledgeBase)
    assert isinstance(rag.embedding_model, EmbeddingModel)
def test_empty_string():
    rag = RAG()
    with pytest.raises(ValueError): 
        rag.answer("")