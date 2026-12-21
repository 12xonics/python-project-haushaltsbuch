from abc import ABC, abstractmethod
from datetime import datetime
from decimal import InvalidOperation
from Kategorie import Kategorie
from Helper.betrag_restriction import betrag_auf_zwei_nachkommastellen_abschneiden


class Buchung(ABC):
    """Abstrakte Oberklasse für alle Buchungen.

    Der Betrag wird immer positiv gespeichert. Was er bedeutet, also wie er
    sich auf Kontostand und Budget auswirkt, legen die Unterklassen fest,
    indem sie die abstrakten Methoden überschreiben.

    >>> Buchung(10, Kategorie("Test"))  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    TypeError: Can't instantiate abstract class Buchung

    Ungültige Beträge werden abgelehnt:

    >>> from Ausgabe import Ausgabe
    >>> Ausgabe(-5, Kategorie("Test"))
    Traceback (most recent call last):
    ValueError: Betrag muss größer als 0 sein.
    """

    def __init__(self, betrag: float, kategorie: Kategorie, beschreibung: str = "", timestamp: datetime | None = None):
        try:
            betrag = betrag_auf_zwei_nachkommastellen_abschneiden(float(betrag))
        except (TypeError, ValueError, InvalidOperation):
            raise ValueError("Betrag muss eine Zahl sein.")
        if betrag <= 0:
            raise ValueError("Betrag muss größer als 0 sein.")
        if not isinstance(kategorie, Kategorie):
            raise TypeError("Kategorie muss vom Typ Kategorie sein.")
        if timestamp is not None and not isinstance(timestamp, datetime):
            raise TypeError("Timestamp muss vom Typ datetime sein.")

        self._betrag: float = betrag
        self._kategorie: Kategorie = kategorie
        self._beschreibung: str = str(beschreibung).strip()
        # Nicht als Default-Parameter, sonst wird datetime.now() nur einmal beim Import ausgewertet.
        self._timestamp: datetime = timestamp if timestamp is not None else datetime.now()

    @property
    def beschreibung(self) -> str:
        return self._beschreibung

    @property
    def timestamp(self) -> datetime:
        return self._timestamp

    @property
    def kategorie(self) -> Kategorie:
        return self._kategorie

    @property
    def betrag(self) -> float:
        """Der Betrag, immer positiv."""
        return self._betrag

    # --- Methoden, die jede Unterklasse überschreiben muss -------------------

    @abstractmethod
    def wirkung_auf_kontostand(self) -> float:
        """Um wie viel Euro diese Buchung den Kontostand verändert."""

    @abstractmethod
    def budget_belastung(self) -> float:
        """Wie viel Euro dieser Buchung auf das Budget ihrer Kategorie angerechnet werden."""

    @abstractmethod
    def art(self) -> str:
        """Name der Buchungsart, z. B. für Anzeige und Speicherdatei."""

    # -------------------------------------------------------------------------

    def get_datum_formatted(self) -> str:
        return self._timestamp.strftime("%d.%m.%Y")

    def __str__(self) -> str:
        """
        >>> from Einnahme import Einnahme
        >>> from Ausgabe import Ausgabe
        >>> print(Einnahme(2100, Kategorie("gehalt"), "November", datetime(2026, 11, 1)))
        Einnahme / 01.11.2026 / +2100.00€ / Gehalt / November
        >>> print(Ausgabe(54.90, Kategorie("lebensmittel"), "Wocheneinkauf", datetime(2026, 11, 14)))
        Ausgabe / 14.11.2026 / -54.90€ / Lebensmittel / Wocheneinkauf
        """
        return (f"{self.art()} / {self.get_datum_formatted()} / {self.wirkung_auf_kontostand():+.2f}€ / "
                f"{self._kategorie.bezeichnung} / {self._beschreibung}")
