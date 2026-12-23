from Kategorie import Kategorie
from Buchung import Buchung
from Ausgabe import Ausgabe
from Einnahme import Einnahme
from Monatsbericht import Monatsbericht


class Haushaltsbuch:
    """Verwaltet Einnahmen, Ausgaben und Kategorien.

    Der Kontostand wird nicht gespeichert, sondern immer aus den Buchungen berechnet:

    >>> hb = Haushaltsbuch()
    >>> lebensmittel = hb.kategorie_hinzufügen("Lebensmittel", 300)
    >>> hb.einnahme_hinzufügen(Einnahme(2100, hb.kategorie_hinzufügen("Gehalt")))
    >>> hb.ausgabe_hinzufügen(Ausgabe(54.90, lebensmittel))
    >>> hb.kontostand
    2045.1
    >>> hb.ausgabe_entfernen(0)
    >>> hb.kontostand
    2100.0
    """

    def __init__(self):
        self.__einnahmen: list[Einnahme] = []
        self.__ausgaben: list[Ausgabe] = []
        self.__kategorien: list[Kategorie] = []

    def __str__(self) -> str:
        """
        >>> hb = Haushaltsbuch()
        >>> hb.einnahme_hinzufügen(Einnahme(2100, hb.kategorie_hinzufügen("Gehalt")))
        >>> hb.ausgabe_hinzufügen(Ausgabe(450, hb.kategorie_hinzufügen("Miete")))
        >>> print(hb)
        Haushaltsbuch: 1 Einnahme(n), 1 Ausgabe(n), 2 Kategorie(n), Kontostand: 1650.00€
        """
        return (f"Haushaltsbuch: {len(self.__einnahmen)} Einnahme(n), {len(self.__ausgaben)} Ausgabe(n), "
                f"{len(self.__kategorien)} Kategorie(n), Kontostand: {self.kontostand:.2f}€")

    # --- Buchungen -----------------------------------------------------------

    def einnahme_hinzufügen(self, einnahme: Einnahme):
        if not isinstance(einnahme, Einnahme):
            raise TypeError("Übergebene Buchung ist keine Einnahme.")
        self.__einnahmen.append(einnahme)

    def ausgabe_hinzufügen(self, ausgabe: Ausgabe):
        if not isinstance(ausgabe, Ausgabe):
            raise TypeError("Übergebene Buchung ist keine Ausgabe.")
        self.__ausgaben.append(ausgabe)

    def einnahme_entfernen(self, index: int):
        self.__entfernen(self.__einnahmen, index)

    def ausgabe_entfernen(self, index: int):
        self.__entfernen(self.__ausgaben, index)

    @staticmethod
    def __entfernen(liste: list, index: int):
        if not 0 <= index < len(liste):
            raise IndexError("Angegebener Index nicht gültig.")
        del liste[index]

    @property
    def einnahmen(self) -> list[Einnahme]:
        return self.__einnahmen

    @property
    def ausgaben(self) -> list[Ausgabe]:
        return self.__ausgaben

    @property
    def buchungen(self) -> list[Buchung]:
        """Alle Buchungen in einer Liste, egal ob Einnahme oder Ausgabe."""
        return self.__einnahmen + self.__ausgaben

    @property
    def kontostand(self) -> float:
        return round(sum((b.wirkung_auf_kontostand() for b in self.buchungen), 0.0), 2)

    def budget_verbraucht(self, kategorie: Kategorie, monat: int, jahr: int) -> float:
        """Summe, die im Monat auf das Budget der Kategorie angerechnet wird."""
        return round(sum((b.budget_belastung() for b in self.buchungen
                          if b.kategorie.bezeichnung == kategorie.bezeichnung
                          and b.timestamp.month == monat and b.timestamp.year == jahr), 0.0), 2)

    def is_over_budget(self, kategorie: Kategorie, monat: int, jahr: int) -> tuple[bool, float, float]:
        """Gibt (überschritten, budget, verbraucht) für einen Monat zurück.

        Kategorien ohne Budget (0) gelten nie als überschritten.

        >>> from datetime import datetime
        >>> hb = Haushaltsbuch()
        >>> k = hb.kategorie_hinzufügen("Lebensmittel", 300)
        >>> hb.ausgabe_hinzufügen(Ausgabe(312.40, k, timestamp=datetime(2026, 11, 14)))
        >>> hb.einnahme_hinzufügen(Einnahme(50, k, timestamp=datetime(2026, 11, 15)))
        >>> hb.is_over_budget(k, 11, 2026)
        (True, 300.0, 312.4)
        >>> hb.is_over_budget(k, 12, 2026)
        (False, 300.0, 0.0)
        """
        verbraucht = self.budget_verbraucht(kategorie, monat, jahr)
        überschritten = kategorie.budget > 0 and verbraucht > kategorie.budget
        return (überschritten, kategorie.budget, verbraucht)

    @property
    def kategorien(self) -> list[Kategorie]:
        return self.__kategorien

    def kategorie_finden(self, bezeichnung: str) -> Kategorie | None:
        if not isinstance(bezeichnung, str):
            raise TypeError("Bezeichnung muss ein String sein.")
        bezeichnung = bezeichnung.strip().capitalize()
        for kategorie in self.__kategorien:
            if kategorie.bezeichnung == bezeichnung:
                return kategorie
        return None

    def kategorie_hinzufügen(self, bezeichnung: str, budget: float = 0) -> Kategorie:
        """Gibt die vorhandene Kategorie zurück oder legt sie neu an.

        So teilen sich alle Buchungen einer Kategorie dasselbe Kategorie-Objekt.

        >>> hb = Haushaltsbuch()
        >>> hb.kategorie_hinzufügen("miete") is hb.kategorie_hinzufügen("Miete ")
        True
        """
        vorhanden = self.kategorie_finden(bezeichnung)
        if vorhanden is not None:
            return vorhanden
        neue_kategorie = Kategorie(bezeichnung, budget)
        self.__kategorien.append(neue_kategorie)
        return neue_kategorie

    def kategorie_entfernen(self, index: int):
        self.__entfernen(self.__kategorien, index)

    def kategorien_anzeigen(self):
        print("Verfügbare Kategorien:")
        for kategorie in self.kategorien:
            print(f"* {kategorie}")

    def monatsbericht_ausgeben(self):
        self.monatsbericht = Monatsbericht(self)
        self.monatsbericht.bericht_anzeigen()
