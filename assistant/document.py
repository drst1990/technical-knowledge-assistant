class Document():
    """Klasse die ein technisches Dokument repräsentiert. Sie enthält Methoden zum Erstellen, Bearbeiten und Speichern von Dokumenten."""
    def __init__(self, title, content, source):
        self.title = title
        self.content = content
        self.source = source

    def word_count(self):
        """Zählt die Anzahl der Wörter im Dokumentinhalt."""
        return len(self.content.split())
    def contains(self,keyword):
        """Überprüft, ob ein bestimmtes Schlüsselwort im Dokumentinhalt enthalten ist."""
        return keyword.lower() in self.content.lower()
    def summary(self):
        """Gibt eine kurze Zusammenfassung des Dokuments zurück."""
        words = self.content.split()
        first_words = words[:20]

        return " ".join(first_words) + "..." if len(words) > 20 else self.content
