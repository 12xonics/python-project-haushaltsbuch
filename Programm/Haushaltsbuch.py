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
        self.__kontostand += einnahme.betrag
        self.__einnahmen.append(einnahme)

    def ausgabe_hinzufügen(self, ausgabe: Ausgabe):
        self.__kontostand += ausgabe.betrag
        self.__ausgaben.append(ausgabe)

    def einnahme_entfernen(self, index: int):
        self.__kontostand -= self.__einnahmen[index].betrag
        del self.__einnahmen[index]

    def ausgabe_entfernen(self, index: int):
        self.__kontostand -= self.__ausgaben[index].betrag
        del self.__ausgaben[index]

    def kategorie_entfernen(self, index: int):
        del self.__kategorien[index]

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
   

    def kategorie_hinzufügen(self, bezeichnung:str, budget: float = None) -> bool:
        for kategorie in self.__kategorien:
            if (kategorie.bezeichnung == bezeichnung.strip().capitalize()):
                return False
            
        neue_kategorie: Kategorie = Kategorie(bezeichnung)
        self.kategorien.append(neue_kategorie)
        return True

    def kategorien_anzeigen(self):
        print("Verfügbare Kategorien:")
        for kategorie in self.kategorien:
            print(f"* {kategorie}")