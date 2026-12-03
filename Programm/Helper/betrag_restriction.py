from decimal import Decimal, ROUND_DOWN

def betrag_auf_zwei_nachkommastellen_abschneiden(budget: float) -> float:
    return float(Decimal(str(budget)).quantize(Decimal("0.01"), rounding=ROUND_DOWN))