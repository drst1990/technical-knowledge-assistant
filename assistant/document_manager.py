from assistant.knowledgebase import KnowledgeBase
from assistant.load_document import load_document
from pathlib import Path

def load_documents(directory: Path) -> KnowledgeBase:
    """Loads all .txt documents from the 'directory' folder and adds them to the knowledge base."""
    my_knowledge_base = KnowledgeBase()
    files = [file for file in directory.glob("*.txt") if file.is_file()]
    for file in files:
        document = load_document(file)
        my_knowledge_base.add_document(document)
    return my_knowledge_base