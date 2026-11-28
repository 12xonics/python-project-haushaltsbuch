

class Monatsbericht:
    def __init__(self, haushaltsbuch):
        self.haushaltsbuch = haushaltsbuch

        print("=== Monatsbericht: Januar 2026 === ")
        print("")

        
        
    def Monatsbericht_einnahmen(self):

        print("Einnahmen des Monats:")
        print("")
        for einnahme in self.haushaltsbuch.einnahmen:
            print(f"{einnahme.betrag:.2f}€ - {einnahme.beschreibung} - Kategorie: {einnahme.kategorie.bezeichnung}")
        print("")
        print(f"Einnahmen gesamt: {sum(einnahme.betrag for einnahme in self.haushaltsbuch.einnahmen):.2f}€")
    

    def Monatsbericht_ausgaben(self):
        print("")
        print("Ausgaben des Monats:")
        print("")
        for ausgabe in self.haushaltsbuch.ausgaben:
            print(f"{ausgabe.betrag:.2f}€ - {ausgabe.beschreibung} - Kategorie: {ausgabe.kategorie.bezeichnung}")
        print("")
        print(f"Ausgaben gesamt: {sum(ausgabe.betrag for ausgabe in self.haushaltsbuch.ausgaben):.2f}€")

    
       

    def saldo_anzeigen(self):
        print("")
        print(f"Saldo: {sum(einnahme.betrag for einnahme in self.haushaltsbuch.einnahmen) - sum(ausgabe.betrag for ausgabe in self.haushaltsbuch.ausgaben):.2f}€")
    