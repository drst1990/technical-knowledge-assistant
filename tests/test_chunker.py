import pytest

from assistant.chunk import Chunk
from assistant.chunk_document import chunk_document
from assistant.document import Document

def test_chunker():
    chunks1 = chunk_document(document=Document(content="Hello World\n\nThis is a test document.\n\nIt has multiple paragraphs.\n\n I am happy to have so many. \n\n thats the last one", title="test_doc", source="test_doc.txt"), chunk_size=2)
    assert len(chunks1) == 3
    assert chunks1[0].content == "Hello World\n\nThis is a test document."
    assert chunks1[0].document_title == "test_doc"
    assert chunks1[0].source == "test_doc.txt"
    assert chunks1[2].content == "thats the last one"
    chunks2 = chunk_document(document=Document(content="eins zwei drei\n\nvier fünf sechs\n\nsieben acht neun\n\nzehn elf zwölf", title="test_doc2", source="test_doc2.txt"), chunk_size=2)
    assert len(chunks2) == 2
    chunks3 = chunk_document(document=Document(content="eins zwei drei", title="test_doc2", source="test_doc2.txt"), chunk_size=2)
    assert len(chunks3) == 1
    chunks4 = chunk_document(document=Document(content="            \n\n                \n\n    ", title="test_doc17", source="test_doc2.txt"), chunk_size=2)
    assert len(chunks4) == 0
    with pytest.raises(ValueError):
        chunk_document(document=Document(content="eins zwei drei\n\nvier fünf sechs\n\nsieben acht neun\n\nzehn elf zwölf", title="test_doc2", source="test_doc2.txt"), chunk_size=0)
    with pytest.raises(ValueError):
        chunk_document(document=Document(content="eins zwei drei\n\nvier fünf sechs\n\nsieben acht neun\n\nzehn elf zwölf", title="test_doc2", source="test_doc2.txt"), chunk_size=-1)
