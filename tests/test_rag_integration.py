from assistant.document import Document
from assistant.knowledgebase import KnowledgeBase
from assistant.embedding import EmbeddingModel
from assistant.fake_llm import FakeLLM
from assistant.rag import RAG
from assistant.rag_pipeline import run_pipeline


def test_rag_integration():

    # Arrange: Dokument und Komponenten vorbereiten
    document = Document(
        title="Python Grundlagen",
        content=(
            "Python ist eine vielseitige Programmiersprache.\n\n"
            "Python wird häufig für Datenanalyse, künstliche Intelligenz "
            "und Automatisierung eingesetzt."
        ),
        source="sample.txt"
    )

    knowledge_base = KnowledgeBase()
    knowledge_base.add_document_with_chunks(document, chunk_size=1)

    embedding_model = EmbeddingModel()

    for chunk in knowledge_base.get_chunks():
        embedding_model.embed_chunk(chunk)

    llm = FakeLLM()

    rag = RAG(
        knowledge_base=knowledge_base,
        embedding_model=embedding_model,
        llm=llm
    )

    # Act: Pipeline ausführen
    query = "Wofür wird Python verwendet?"

    answer = run_pipeline(
        rag=rag,
        query=query,
        top_k=3
    )

    # Assert: Ergebnis und Verarbeitung überprüfen
    assert isinstance(answer, str)
    assert answer == "Das ist eine simulierte Antwort."

    assert llm.last_prompt is not None
    assert query in llm.last_prompt
    assert "Python wird häufig für Datenanalyse" in llm.last_prompt
def test_rag_with_empty_knowledge_base():
    knowledge_base = KnowledgeBase()
    embedding_model = EmbeddingModel()
    llm = FakeLLM()
    rag = RAG(knowledge_base, embedding_model,llm)
    query = "Was ist Python?"
    answer = run_pipeline(rag, query)
    assert isinstance(answer, str)
    assert llm.last_prompt is not None
    assert query in llm.last_prompt
    assert "Inhalt:" not in llm.last_prompt


def test_search_without_relevant_chunks():

    # Arrange
    document = Document(
        title="Python Grundlagen",
        content=(
            "Python ist eine vielseitige Programmiersprache.\n\n"
            "Python wird für Datenanalyse und künstliche Intelligenz eingesetzt."
        ),
        source="sample.txt"
    )

    knowledge_base = KnowledgeBase()
    knowledge_base.add_document_with_chunks(document, chunk_size=1)

    embedding_model = EmbeddingModel()

    for chunk in knowledge_base.get_chunks():
        embedding_model.embed_chunk(chunk)

    # Act
    results = knowledge_base.search_semantic(
        query="Wie funktioniert ein Verbrennungsmotor?",
        embedding_model=embedding_model,
        top_k=3,
        min_score=1.0
    )

    # Assert
    assert results == []
    