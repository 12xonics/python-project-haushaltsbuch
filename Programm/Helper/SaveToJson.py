import json

DATEINAME = "haushaltsbuch.json"


def speichern(haushaltsbuch):
    """Schreibt Kategorien und alle Buchungen in die JSON-Datei.

    Die Buchungsart kommt aus buchung.art().
    """
    daten: dict = {
        "kategorien": [],
        "buchungen": [],
    }

    for kategorie in haushaltsbuch.kategorien:
        daten["kategorien"].append({
            "bezeichnung": kategorie.bezeichnung,
            "budget": kategorie.budget,
        })

    for buchung in haushaltsbuch.buchungen:
        daten["buchungen"].append({
            "typ": buchung.art(),
            "betrag": buchung.betrag,
            "kategorie": buchung.kategorie.bezeichnung,
            "beschreibung": buchung.beschreibung,
            "timestamp": buchung.timestamp.isoformat(),
        })

    with open(DATEINAME, "w", encoding="utf-8") as file:
        json.dump(daten, file, indent=4, ensure_ascii=False)
