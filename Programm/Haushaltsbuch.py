from Kategorie import Kategorie
from Ausgabe import Ausgabe
from Einnahme import Einnahme
from Monatsbericht import Monatsbericht

class Haushaltsbuch:
    def __init__(self):
        self.__einnahmen: list[Einnahme] = []
        self.__ausgaben: list[Ausgabe] = []
        self.__kategorien: list[Kategorie] = []
        self.__kontostand: float = 0.0

    def einnahme_hinzufügen(self, einnahme: Einnahme):
        if isinstance(einnahme, Einnahme):
            self.__kontostand += einnahme.betrag
            self.__einnahmen.append(einnahme)
        else:
            raise Exception("Übergebene Einnahme ist nicht vom Typ Einnahme.")

    def ausgabe_hinzufügen(self, ausgabe: Ausgabe):
        if isinstance(ausgabe, Ausgabe):
            self.__kontostand += ausgabe.betrag
            self.__ausgaben.append(ausgabe)
        else:
            raise Exception("Übergebe Ausgabe ist nicht vom Typ Ausgabe.")

    def einnahme_entfernen(self, index: int):
        try:
            self.__kontostand -= self.__einnahmen[index].betrag
            del self.__einnahmen[index]
        except IndexError:
            raise Exception("Angegebener Index nicht gültig.")

    def ausgabe_entfernen(self, index: int):
        try:
            self.__kontostand -= self.__ausgaben[index].betrag
            del self.__ausgaben[index]
        except IndexError:
            raise Exception("Angegebener Index nicht gültig.")

    def kategorie_entfernen(self, index: int):
        try:
            del self.__kategorien[index]
        except IndexError:
            raise Exception("Angegebener Index nicht gültig.")

    def set_budget_for_categories(self, bezeichnung: str, budget: float):
        bezeichnung = bezeichnung.strip().capitalize()

        for einnahme in self.__einnahmen:
            if einnahme.kategorie.bezeichnung == bezeichnung:
                einnahme.kategorie.budget = budget

        for ausgabe in self.__ausgaben:
            if ausgabe.kategorie.bezeichnung == bezeichnung:
                ausgabe.kategorie.budget = budget

    def is_over_budget(self, bezeichnung):
        category_budget = 0
        saldo = 0
        for kategorie in self.__kategorien:
            if kategorie.bezeichnung == bezeichnung:
                if kategorie.budget > 0:
                    category_budget = kategorie.budget
                else:
                    return (False, 0, 0)

        for ausgabe in self.__ausgaben:
            if ausgabe.kategorie.bezeichnung == bezeichnung:
                saldo -= ausgabe.betrag

        for einnahme in self.__einnahmen:
            if einnahme.kategorie.bezeichnung == bezeichnung:
                saldo -= einnahme.betrag

        if category_budget and saldo > category_budget:
            return (True, category_budget, saldo - category_budget)
        else:
            return (False, 0, 0) 

    @property
    def einnahmen(self):
        return self.__einnahmen

    @property
    def ausgaben(self):
        return self.__ausgaben

    @property
    def kategorien(self):
        return self.__kategorien

    @property
    def kontostand(self):
        return self.__kontostand

    def berechne_kontostand(self):        
        self.__kontostand += sum(einnahme.betrag for einnahme in self.einnahmen) + sum(ausgabe.betrag for ausgabe in self.ausgaben)

    def monatsbericht_ausgeben(self):
        # Erstellt neues Monatsbericht Objekt und übergibt das Haushaltsbuch
        self.monatsbericht = Monatsbericht(self)
        self.monatsbericht.bericht_anzeigen()
   
    def kategorie_hinzufügen(self, bezeichnung:str, budget: float = 0) -> bool:
        for kategorie in self.__kategorien:
            if (kategorie.bezeichnung == bezeichnung.strip().capitalize()):
                return False
            
        neue_kategorie: Kategorie = Kategorie(bezeichnung, budget)
        self.kategorien.append(neue_kategorie)
        return True

    def kategorien_anzeigen(self):
        print("Verfügbare Kategorien:")
        for kategorie in self.kategorien:
            print(f"* {kategorie}")