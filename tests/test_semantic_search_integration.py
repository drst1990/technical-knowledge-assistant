from assistant.knowledgebase  import KnowledgeBase
from assistant.chunk_document import chunk_document
from assistant.load_document import load_document
from assistant.embedding import EmbeddingModel
def test_add_document_with_chunks(tmp_path):
    knowledge_base = KnowledgeBase()
    file = tmp_path / "first_file.txt"
    file.write_text("zwei drei vier fünf\n\n sechs sieben acht\n\n neun zehn elf\n\nzehn elf zwölf\n\n banane apfel aal", encoding="utf-8")
    assert file.exists()
    document = load_document(tmp_path / "first_file.txt")
    chunks = chunk_document(document, chunk_size=2)
    knowledge_base.add_chunks(chunks)
    embedding_model = EmbeddingModel()
    for i, chunk in enumerate(chunks):
        embedding_model.embed_chunk(chunk)

    query = "welche Früchte sind in dem Text enthalten?"
    results = knowledge_base.search_semantic(query, embedding_model, top_k=2)
    assert len(results) == 2
    assert "banane apfel aal" in results[0][0].content
    assert results[0][1] > results[1][1]
    #print results and ranks
    print("--- SEMANTIC SEARCH RESULTS ---")
    for rank, (chunk, score) in enumerate(results, start=1):
        print("Rank:", rank)
        print("Score:", score)
        print("Source: ", chunk.source)
        print("Content: ", chunk.content)

