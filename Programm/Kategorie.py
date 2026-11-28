class Kategorie:
    def __init__(self, bezeichnung: str, budget: float = None):
        self.__bezeichnung: str = bezeichnung.strip().capitalize()
        self.__budget: float = budget

    @property
    def bezeichnung(self):
        return self.__bezeichnung

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        self.__budget = value

    def __str__(self):
        if self.budget:
            return f"{self.bezeichnung} / {self.budget:.2f}€"
        return f"{self.bezeichnung} / Kein Budget"