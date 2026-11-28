import datetime

class Monatsbericht:


    def __init__(self, haushaltsbuch): 
        
        self.haushaltsbuch = haushaltsbuch #speichert Zugriff auf Haushaltsbuch
        self.month : int = datetime.datetime.now().month
        self.year :int  = datetime.datetime.now().year

    def bericht_anzeigen(self):
        datum = datetime.date(self.year, self.month, 1)

        print(f"=== Monatsbericht: {datum.strftime("%B %Y")} ===")
        print("")

        self.Monatsbericht_einnahmen()
        self.Monatsbericht_ausgaben()
        self.saldo_anzeigen()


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

    def zeitraum_aendern(self, month, year):
        self.month = month
        self.year = year

        
    def Monatsbericht_einnahmen(self):
        self.einnahmen_gesamt = 0.0
        print("Einnahmen des Monats:")
        print("")
        for einnahme in self.haushaltsbuch.einnahmen:
            if einnahme.timestamp.month == self.month and einnahme.timestamp.year == self.year: #compares date of einnahme with desired date (year and month)
                print(f"Kategorie: {einnahme.kategorie.bezeichnung}\n{einnahme.betrag:.2f}€ {einnahme.beschreibung}")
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
            if ausgabe.timestamp.month == self.month and ausgabe.timestamp.year == self.year:
                print(f"Kategorie: {ausgabe.kategorie.bezeichnung}\n{ausgabe.betrag:.2f}€ - {ausgabe.beschreibung}")
                self.ausgaben_gesamt += ausgabe.betrag
        print("")
        print(f"Ausgaben gesamt: {self.ausgaben_gesamt:.2f}€")
        print("===============")

    
       

    def saldo_anzeigen(self):
        print("")
        saldo = self.einnahmen_gesamt - self.ausgaben_gesamt
        if saldo >= 0: #changes color depending if negative or positive saldo
            print(f"\033[92mSaldo: {saldo:.2f}€\033[0m")
        else:
            print(f"\033[91mSaldo: {saldo:.2f}€\033[0m")

