from Helper.betrag_restriction import betrag_auf_zwei_nachkommastellen_abschneiden

class Kategorie:
    def __init__(self, bezeichnung: str, budget: float = 0):
        self.__bezeichnung: str = bezeichnung.strip().capitalize()
        self.__budget: float = betrag_auf_zwei_nachkommastellen_abschneiden(float(budget))


    @property
    def bezeichnung(self):
        return self.__bezeichnung

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if float(value) >= 0:
            self.__budget = betrag_auf_zwei_nachkommastellen_abschneiden(float(value))
        else:
            raise Exception("Budget kann nicht negativ sein.")

    def __str__(self):
        if self.budget > 0:
            return f"{self.bezeichnung} / {self.budget:.2f}€"
        return f"{self.bezeichnung} / Kein Budget"