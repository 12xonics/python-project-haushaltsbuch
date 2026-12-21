from Buchung import Buchung


class Ausgabe(Buchung):
    """Eine Ausgabe verringert den Kontostand und wird voll auf das Budget ihrer Kategorie angerechnet.

    >>> from Kategorie import Kategorie
    >>> einkauf = Ausgabe(54.90, Kategorie("Lebensmittel"))
    >>> einkauf.wirkung_auf_kontostand()
    -54.9
    >>> einkauf.budget_belastung()
    54.9
    >>> einkauf.art()
    'Ausgabe'
    """

    def wirkung_auf_kontostand(self) -> float:
        return -self.betrag

    def budget_belastung(self) -> float:
        return self.betrag

    def art(self) -> str:
        return "Ausgabe"
