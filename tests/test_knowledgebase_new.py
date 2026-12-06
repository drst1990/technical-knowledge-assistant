import pytest

from assistant.knowledgebase import KnowledgeBase
from assistant.document import Document

def test_null():
    knowledge_base = KnowledgeBase()
    assert knowledge_base.get_documents() == []
    assert knowledge_base.get_chunks() == []

def test_add():
    knowledge_base = KnowledgeBase()
    document = Document("5 paragraphs", "eins zwei drei vier fünf\n\n sechs sieben acht\n\n neun zehn elf\n\nzehn elf zwölf\n\n banane apfel aal", "self")
    knowledge_base.add_document_with_chunks(document, chunk_size=2)
    assert knowledge_base.get_documents() == [document]
    assert len(knowledge_base.get_chunks()) == 3
    assert knowledge_base.get_chunks()[2].content == "banane apfel aal"
    assert knowledge_base.get_chunks()[0].document_title == "5 paragraphs"
    assert knowledge_base.get_chunks()[0].source == "self"
def test_search_chunks_positive():
    knowledge_base = KnowledgeBase()
    document = Document("5 paragraphs", "eins zwei drei vier fünf\n\n sechs sieben acht\n\n neun zehn elf\n\nzehn elf zwölf\n\n banane apfel aal", "self")
    knowledge_base.add_document_with_chunks(document, chunk_size=2)
    results = knowledge_base.search_chunks("baNAnE")
    assert len(results) == 1
    assert results[0].content == "banane apfel aal"
def test_search_chunks_negative():
    knowledge_base = KnowledgeBase()
    document = Document("5 paragraphs", "eins zwei drei vier fünf\n\n sechs sieben acht\n\n neun zehn elf\n\nzehn elf zwölf\n\n banane apfel aal", "self")
    knowledge_base.add_document_with_chunks(document, chunk_size=2)
    results = knowledge_base.search_chunks("orange")
    assert len(results) == 0
