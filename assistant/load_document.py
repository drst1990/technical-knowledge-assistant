from pathlib import Path
from assistant.document import Document

def load_document(path: Path) -> Document:
    """Lädt ein Dokument aus einer Textdatei und erstellt ein Document-Objekt."""

    content = path.read_text(encoding="utf-8")
    source = path.name
    title = path.stem
    document = Document(title, content, source)
    return document    

if __name__ == "__main__":
    document = load_document(data / "sample.txt")
    print(document.title)
    print(document.word_count())
    print(document.summary())