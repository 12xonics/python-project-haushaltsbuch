from Buchung import Buchung


class Einnahme(Buchung):
    """Eine Einnahme erhöht den Kontostand und belastet kein Budget.

    >>> from Kategorie import Kategorie
    >>> gehalt = Einnahme(2100, Kategorie("Gehalt"))
    >>> gehalt.wirkung_auf_kontostand()
    2100.0
    >>> gehalt.budget_belastung()
    0.0
    >>> gehalt.art()
    'Einnahme'
    """

    def wirkung_auf_kontostand(self) -> float:
        return self.betrag

    def budget_belastung(self) -> float:
        return 0.0

    def art(self) -> str:
        return "Einnahme"
