from pathlib import Path
from assistant.document_manager import load_documents
def test_load_documents(tmp_path):
    file = tmp_path / "first_file.txt"
    file.write_text("Hello World", encoding="utf-8")
    assert file.exists()
    file = tmp_path / "second_file.txt"
    file.write_text("eins zwei drei", encoding="utf-8")
    knowledge_base = load_documents(tmp_path)
    assert len(knowledge_base.get_documents()) == 2
    assert knowledge_base.get_documents()[0].content == "Hello World"
    assert knowledge_base.get_documents()[0].title == "first_file"
    assert knowledge_base.get_documents()[1].content == "eins zwei drei"
    assert knowledge_base.get_documents()[1].title == "second_file"

def test_empty_knowledge_base(tmp_path):
    knowledge_base = load_documents(tmp_path)
    assert len(knowledge_base.get_documents()) == 0
