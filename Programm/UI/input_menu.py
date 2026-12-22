def input_menu(message: str) -> int | str | None:
    """Nimmt die Auswahl im Hauptmenu entgegen.
    Gibt "q" zurück wenn das Programm beendet werden soll, sonst die eingegebene Zahl. Gibt None zurück wenn die Eingabe ungültig ist."""
    
    eingabe = input(message).strip().lower()
    if eingabe == "q" or eingabe == "quit":
        return "q"
    try:
        return int(eingabe)
    except ValueError:
        return None
