import pytest

from assistant import document
from assistant.document import Document


def test_regular():

    document = Document("regular", "eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig", "gehirn")
    print(document.content)
    assert document.word_count() == 20
    assert document.contains("eiNs") 
    assert not document.contains("neuf") 
    assert document.summary() == "eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig"


def test_large():
    document = Document("large", "Über 500 Mitarbeiter:innen arbeiten an unserem Hauptstandort in Pischelsdorf heute daran, die Welt auch morgen mit Energie, Kommunikation und Mobilität nachhaltig und gut zu versorgen. Wir wollen, dass es passt – für dich und uns. Und deshalb bieten wir dir ein vernünftiges, vielfältiges und allen voran freundliches Arbeitsumfeld, Internationalität und Raum zur Entfaltung. Wir gehören übrigens auch zur Knill Gruppe, einem über 300 Jahre alten Familienunternehmen im Privateigentum und Sitz in Weiz.", "online")
    assert not document.word_count() == 312
    assert document.contains("arbeiTeN")
    assert document.summary().endswith("...")

def test_empty():
    document = Document("empty", "", "vakuum")
    assert document.word_count()==0