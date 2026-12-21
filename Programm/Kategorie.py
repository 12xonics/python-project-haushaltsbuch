from Helper.betrag_restriction import betrag_auf_zwei_nachkommastellen_abschneiden


class Kategorie:
    """Eine Kategorie mit optionalem Monatsbudget (0 = kein Budget).

    >>> k = Kategorie("  lebensmittel ", 300)
    >>> print(k)
    Lebensmittel / 300.00€
    >>> k.budget = -1
    Traceback (most recent call last):
    ValueError: Budget kann nicht negativ sein.
    """

    def __init__(self, bezeichnung: str, budget: float = 0):
        if not str(bezeichnung).strip():
            raise ValueError("Kategorie braucht eine Bezeichnung.")
        self.__bezeichnung: str = str(bezeichnung).strip().capitalize()
        self.budget = budget  # läuft über den Setter und wird dadurch geprüft

    @property
    def bezeichnung(self):
        return self.__bezeichnung

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if float(value) < 0:
            raise ValueError("Budget kann nicht negativ sein.")
        self.__budget = betrag_auf_zwei_nachkommastellen_abschneiden(float(value))

    def __str__(self):
        if self.budget > 0:
            return f"{self.bezeichnung} / {self.budget:.2f}€"
        return f"{self.bezeichnung} / Kein Budget"
