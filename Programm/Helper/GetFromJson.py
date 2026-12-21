import json
from datetime import datetime
from pathlib import Path
from Haushaltsbuch import Haushaltsbuch
from Einnahme import Einnahme
from Ausgabe import Ausgabe
from Helper.SaveToJson import DATEINAME


def laden() -> tuple[Haushaltsbuch, str | None]:
    """Lädt das Haushaltsbuch aus der JSON-Datei.

    Gibt (haushaltsbuch, meldung) zurück. Die Meldung ist None, wenn alles geklappt hat,
    sonst ein verständlicher Text für den Benutzer. Bei einer fehlerhaften Datei wird ein
    leeres Haushaltsbuch zurückgegeben und die Datei als Sicherung umbenannt.
    """
    pfad = Path(DATEINAME)
    if not pfad.exists():
        return Haushaltsbuch(), "Keine gespeicherten Daten gefunden. Es wird ein neues Haushaltsbuch angelegt."

    haushaltsbuch = Haushaltsbuch()

    # Welche Klasse zu welchem "typ" gehört und in welche Liste sie kommt.
    buchungsarten = {
        "Einnahme": (Einnahme, haushaltsbuch.einnahme_hinzufügen),
        "Ausgabe": (Ausgabe, haushaltsbuch.ausgabe_hinzufügen),
    }

    try:
        with pfad.open("r", encoding="utf-8") as file:
            daten: dict = json.load(file)

        for eintrag in daten["kategorien"]:
            haushaltsbuch.kategorie_hinzufügen(eintrag["bezeichnung"], eintrag["budget"])

        for eintrag in daten["buchungen"]:
            buchungsklasse, hinzufügen = buchungsarten[eintrag["typ"]]
            buchung = buchungsklasse(
                eintrag["betrag"],
                haushaltsbuch.kategorie_hinzufügen(eintrag["kategorie"]),
                eintrag["beschreibung"],
                datetime.fromisoformat(eintrag["timestamp"]),
            )
            hinzufügen(buchung)

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as fehler:
        sicherung = pfad.with_name(pfad.name + ".bak")
        pfad.replace(sicherung)
        return Haushaltsbuch(), (f"Die Datei {DATEINAME} ist fehlerhaft ({fehler}). "
                                 f"Sie wurde als {sicherung.name} gesichert, es wird ein neues Haushaltsbuch angelegt.")

    return haushaltsbuch, None
