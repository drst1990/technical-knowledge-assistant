from assistant.chunk import Chunk
def test_chunk_contains():
    chunk1 = Chunk(content="Hello World", document_title="first_file", source=str("first_file.txt"))
    chunk2 = Chunk(content="eins zwei drei", document_title="second_file", source=str("second_file.txt"))
    assert chunk1.contains("Hello")
    assert chunk1.contains("hELLo")
    assert not chunk1.contains("") 
def test_chunk_embedding_true():
    chunk = Chunk(content="Hello World", document_title="first_file", source=str("first_file.txt"), embedding=[0.1, 0.2, 0.3])
    assert chunk.embedding == [0.1, 0.2, 0.3]
def test_chunk_embedding_false():
    chunk = Chunk(content="Hello World", document_title="first_file", source=str("first_file.txt"))
    assert chunk.embedding  is None 