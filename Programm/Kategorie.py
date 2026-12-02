class Kategorie:
    def __init__(self, bezeichnung: str, budget: float = 0):
        self.__bezeichnung: str = bezeichnung.strip().capitalize()
        self.__budget: float = float(budget)


    @property
    def bezeichnung(self):
        return self.__bezeichnung

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if float(value) >= 0:
            self.__budget = value
        else:
            raise Exception("Budget kann nicht negativ sein.")

    def __str__(self):
        if self.budget > 0:
            return f"{self.bezeichnung} / {self.budget:.2f}€"
        return f"{self.bezeichnung} / Kein Budget"