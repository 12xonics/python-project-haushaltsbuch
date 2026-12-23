import datetime

class Monatsbericht:
    """Erstellt den Bericht für einen Monat: Einnahmen, Ausgaben und Saldo.

    >>> from datetime import datetime
    >>> from Haushaltsbuch import Haushaltsbuch
    >>> from Einnahme import Einnahme
    >>> from Ausgabe import Ausgabe
    >>> hb = Haushaltsbuch()
    >>> miete = hb.kategorie_hinzufügen("Miete")
    >>> hb.einnahme_hinzufügen(Einnahme(2100, hb.kategorie_hinzufügen("Gehalt"), "Lohn", datetime(2026, 11, 1)))
    >>> hb.ausgabe_hinzufügen(Ausgabe(450, miete, "November", datetime(2026, 11, 3)))
    >>> hb.ausgabe_hinzufügen(Ausgabe(450, miete, "Dezember", datetime(2026, 12, 3)))

    Monatswechsel über den Jahreswechsel hinweg:

    >>> bericht = Monatsbericht(hb)
    >>> bericht.zeitraum_aendern(1, 2027)
    >>> bericht.vorheriger_monat()
    >>> bericht.vorheriger_monat()
    >>> (bericht.month, bericht.year)
    (11, 2026)

    Nur Buchungen des gewählten Monats werden gezählt:

    >>> bericht.Monatsbericht_ausgaben()
    <BLANKLINE>
    Ausgaben des Monats:
    <BLANKLINE>
    Kategorie: Miete
    -450.00€ - November
    <BLANKLINE>
    Ausgaben gesamt: 450.00€
    ===============
    >>> bericht.ausgaben_gesamt
    450.0

    Kategoriebezogene Summierung der monatlichen Ausgaben:

    >>> hb.ausgabe_hinzufügen(Ausgabe(50, miete, "November", timestamp=datetime(2026, 11, 15)))
    >>> essen = hb.kategorie_hinzufügen("Essen")
    >>> hb.ausgabe_hinzufügen(Ausgabe(12.50, essen, timestamp=datetime(2026, 11, 20)))
    >>> bericht.ausgaben_nach_kategorie()
    <BLANKLINE>
    Ausgaben nach Kategorie:
    <BLANKLINE>
    Miete: 500.00€
    Essen: 12.50€
    ===============

    Kategorieauswertung für Monat ohne Ausgaben:

    >>> bericht.zeitraum_aendern(1, 2027)
    >>> bericht.ausgaben_nach_kategorie()
    <BLANKLINE>
    Ausgaben nach Kategorie:
    <BLANKLINE>
    ===============

    Jahreswechsel beim Vorwärtsblättern:

    >>> bericht.zeitraum_aendern(12, 2026)
    >>> bericht.naechster_monat()
    >>> (bericht.month, bericht.year)
    (1, 2027)

    Saldoberechnung für Monat ohne Buchungen:

    >>> bericht.saldo_berechnen()
    0.0

    Berechnung eines negativen Saldos:

    >>> bericht.zeitraum_aendern(12, 2026)
    >>> bericht.saldo_berechnen()
    -450.0

    

    """

    def __init__(self, haushaltsbuch): 
        self.haushaltsbuch = haushaltsbuch #speichert Zugriff auf Haushaltsbuch
        self.month : int = datetime.datetime.now().month
        self.year :int  = datetime.datetime.now().year

    def saldo_berechnen(self) -> float:
        """Polymorph: Jede Buchung des Monats liefert selbst ihr Vorzeichen."""
        return round(sum((buchung.wirkung_auf_kontostand() for buchung in self.haushaltsbuch.buchungen
                          if self._im_zeitraum(buchung)), 0.0), 2)

    def __str__(self) -> str:
        """
        >>> from datetime import datetime
        >>> from Haushaltsbuch import Haushaltsbuch
        >>> from Einnahme import Einnahme
        >>> from Ausgabe import Ausgabe
        >>> hb = Haushaltsbuch()
        >>> hb.einnahme_hinzufügen(Einnahme(2100, hb.kategorie_hinzufügen("Gehalt"), timestamp=datetime(2026, 11, 1)))
        >>> hb.ausgabe_hinzufügen(Ausgabe(854.90, hb.kategorie_hinzufügen("Miete"), timestamp=datetime(2026, 11, 3)))
        >>> bericht = Monatsbericht(hb)
        >>> bericht.zeitraum_aendern(11, 2026)
        >>> print(bericht)
        Monatsbericht 11/2026: Saldo +1245.10€
        """
        return f"Monatsbericht {self.month:02d}/{self.year}: Saldo {self.saldo_berechnen():+.2f}€"

    def bericht_anzeigen(self):
        datum = datetime.date(self.year, self.month, 1)

        print(f"=== Monatsbericht: {datum.strftime("%B %Y")} ===")
        print("")

        self.Monatsbericht_einnahmen()
        self.Monatsbericht_ausgaben()
        self.saldo_anzeigen()
        self.ausgaben_nach_kategorie()


    def vorheriger_monat(self):
        self.month -= 1
        if self.month < 1:
            self.month = 12
            self.year -= 1

    def naechster_monat(self):
        self.month += 1
        if self.month > 12:
            self.month = 1
            self.year += 1

    def _im_zeitraum(self, buchung) -> bool:
        """Prüft, ob die Buchung im ausgewählten Monat und Jahr liegt."""
        return buchung.timestamp.month == self.month and buchung.timestamp.year == self.year

    def zeitraum_aendern(self, month, year):
        self.month = month
        self.year = year

        
    def Monatsbericht_einnahmen(self):
        self.einnahmen_gesamt = 0.0
        print("Einnahmen des Monats:")
        print("")
        for einnahme in self.haushaltsbuch.einnahmen:
            if self._im_zeitraum(einnahme):
                print(f"Kategorie: {einnahme.kategorie.bezeichnung}\n+{einnahme.betrag:.2f}€ - {einnahme.beschreibung}")
                self.einnahmen_gesamt += einnahme.betrag
        print("")
        print(f"Einnahmen gesamt: {self.einnahmen_gesamt:.2f}€")
        print("===============")
    

    def Monatsbericht_ausgaben(self):
        self.ausgaben_gesamt = 0.0
        print("")
        print("Ausgaben des Monats:")
        print("")
        for ausgabe in self.haushaltsbuch.ausgaben:
            if self._im_zeitraum(ausgabe):
                print(f"Kategorie: {ausgabe.kategorie.bezeichnung}\n-{ausgabe.betrag:.2f}€ - {ausgabe.beschreibung}")
                self.ausgaben_gesamt += ausgabe.betrag
        print("")
        print(f"Ausgaben gesamt: {self.ausgaben_gesamt:.2f}€")
        print("===============")

    def ausgaben_nach_kategorie(self):
        """summiert die Ausgaben des Monats nach Kategorie und gibt sie aus."""

        kategorien = {}

        for ausgabe in self.haushaltsbuch.ausgaben:
            if self._im_zeitraum(ausgabe):
                kategorie = ausgabe.kategorie.bezeichnung
                if kategorie not in kategorien:
                    kategorien[kategorie] = 0.0
                kategorien[kategorie] += ausgabe.betrag
        print("")
        print("Ausgaben nach Kategorie:")
        print("")
        for kategorie, betrag in kategorien.items():
            print(f"{kategorie}: {betrag:.2f}€")

        print("===============")
    
       

    def saldo_anzeigen(self):
        print("")
        saldo = self.saldo_berechnen()
        if saldo >= 0: #changes color depending if negative or positive saldo
            print(f"\033[92mSaldo: {saldo:.2f}€\033[0m")
        else:
            print(f"\033[91mSaldo: {saldo:.2f}€\033[0m")

