class Chunk:
    def __init__(self, content: str, document_title: str, source: str, embedding=None):
        self.content = content
        self.document_title = document_title
        self.source = source
        self.embedding = embedding  # Store the embedding vector

    def word_count(self) -> int:
        """Zählt die Anzahl der Wörter im Chunk-Inhalt."""
        return len(self.content.split())
    def contains(self, keyword: str | None) -> bool:
        """Überprüft, ob ein bestimmtes Schlüsselwort im Chunk-Inhalt enthalten ist."""
        if not keyword:
            return False
        return keyword.lower() in self.content.lower()      