import pytest

from assistant.knowledgebase import KnowledgeBase
from assistant.document import Document

def test_null():
    knowledge_base = KnowledgeBase()
    assert knowledge_base.get_documents() == []

def test_add():
    knowledge_base = KnowledgeBase()
    document = Document("large", "Über 500 Mitarbeiter:innen arbeiten an unserem Hauptstandort in Pischelsdorf heute daran, die Welt auch morgen mit Energie, Kommunikation und Mobilität nachhaltig und gut zu versorgen. Wir wollen, dass es passt – für dich und uns. Und deshalb bieten wir dir ein vernünftiges, vielfältiges und allen voran freundliches Arbeitsumfeld, Internationalität und Raum zur Entfaltung. Wir gehören übrigens auch zur Knill Gruppe, einem über 300 Jahre alten Familienunternehmen im Privateigentum und Sitz in Weiz.", "online")
    knowledge_base.add_document(document)
    assert knowledge_base.get_documents() == [document]

def test_search_positive():
    knowledge_base = KnowledgeBase()
    document = Document("large", "Über 500 Mitarbeiter:innen arbeiten an unserem Hauptstandort in Pischelsdorf heute daran, die Welt auch morgen mit Energie, Kommunikation und Mobilität nachhaltig und gut zu versorgen. Wir wollen, dass es passt – für dich und uns. Und deshalb bieten wir dir ein vernünftiges, vielfältiges und allen voran freundliches Arbeitsumfeld, Internationalität und Raum zur Entfaltung. Wir gehören übrigens auch zur Knill Gruppe, einem über 300 Jahre alten Familienunternehmen im Privateigentum und Sitz in Weiz.", "online")
    knowledge_base.add_document(document)
    assert knowledge_base.search_documents("Pischelsdorf") == [document]
def test_search_negative():
    knowledge_base = KnowledgeBase()
    document = Document("large", "Über 500 Mitarbeiter:innen arbeiten an unserem Hauptstandort in Pischelsdorf heute daran, die Welt auch morgen mit Energie, Kommunikation und Mobilität nachhaltig und gut zu versorgen. Wir wollen, dass es passt – für dich und uns. Und deshalb bieten wir dir ein vernünftiges, vielfältiges und allen voran freundliches Arbeitsumfeld, Internationalität und Raum zur Entfaltung. Wir gehören übrigens auch zur Knill Gruppe, einem über 300 Jahre alten Familienunternehmen im Privateigentum und Sitz in Weiz.", "online")
    knowledge_base.add_document(document)
    assert  knowledge_base.search_documents("kabuki") == []