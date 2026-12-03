from datetime import datetime
from Kategorie import Kategorie
from Helper.betrag_restriction import betrag_auf_zwei_nachkommastellen_abschneiden

class Buchung:
    def __init__(self, betrag: float, kategorie: Kategorie, beschreibung: str = "Keine Beschreibung", timestamp: datetime = datetime.now()):
        self._timestamp: datetime = timestamp
        self._betrag: float = betrag_auf_zwei_nachkommastellen_abschneiden(float(betrag))
        self._kategorie: Kategorie = kategorie
        self._beschreibung: str = beschreibung

    @property
    def beschreibung(self):
        return self._beschreibung

    @property
    def timestamp(self):
        return self._timestamp

    @property
    def kategorie(self):
        return self._kategorie

    @property
    def betrag(self):
        return self._betrag

    def __str__(self):
        return f"{self.get_datum_formatted()} / {abs(self._betrag):.2f}€ / {self._kategorie.bezeichnung} / {self._beschreibung}"

    def get_datum_formatted(self) -> str:
        return self._timestamp.strftime("%d.%m.%Y")

