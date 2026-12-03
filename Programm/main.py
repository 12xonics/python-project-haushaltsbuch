from UI.UIRenderer import render_main_menu, render_error_message, clear_ui, render_success_message, render_information_message
from UI.input_int import input_int
from UI.input_buchung import input_betrag
from UI.input_yes_no import input_yes_no
from Enums.MenuPointer import PointingAt 
from Einnahme import Einnahme
from Ausgabe import Ausgabe
from Kategorie import Kategorie
from Haushaltsbuch import Haushaltsbuch
from Helper.SaveToJson import speichern
from Helper.GetFromJson import laden
from Monatsbericht import Monatsbericht

haushaltsbuch: Haushaltsbuch = Haushaltsbuch()
laden(haushaltsbuch)
haushaltsbuch.berechne_kontostand()

running: bool = True
pointer: int = PointingAt.MainMenu.value

while running:
    match pointer:
        case PointingAt.MainMenu.value:
            clear_ui()
            render_main_menu(haushaltsbuch.kontostand)
            auswahl = input_int("Wähle mit einer Zahleneingabe das nächste Menu aus.\n> ")
            if auswahl and PointingAt.value_exists(auswahl):
                pointer = auswahl
            else:
                render_error_message("Es gibt kein Menu für diese Auswahl")

        case PointingAt.EinnahmenErfassen.value:
            clear_ui()

            betrag: float = 0
            kategorie: Kategorie = None
            beschreibung: str = ""
            steps: int = 0
            done: bool = False

            while not done:
                match steps:
                    case 0:
                        eingabe: float = input_betrag("Gib den Betrag deiner Einnahme an. \n> ")
                        if eingabe:
                            betrag = eingabe
                            steps += 1
                        else:
                            render_error_message("Eingegebener Betrag ungültig")

                    case 1:
                        haushaltsbuch.kategorien_anzeigen()
                        eingabe: str = input("Gib die Kategorie deiner Einnahme an oder erstelle sie \n> ")
                        if eingabe.strip():
                            haushaltsbuch.kategorie_hinzufügen(eingabe)
                            kategorie = Kategorie(eingabe)
                            steps += 1
                        else:
                            render_error_message("Es muss eine Kategorie angegeben werden")

                    case 2:
                        eingabe: str = input("Gib eine Beschreibung für deine Einnahme an (optional) \n> ")
                        beschreibung = eingabe.strip()
                        steps += 1

                    case 3:
                        clear_ui()
                        print(f"Betrag: {betrag:.02f}€")
                        print(f"Kategorie: {kategorie.bezeichnung}")
                        print(f"Beschreibung: {beschreibung}")
                        eingabe = input_yes_no("Diese Einnahme buchen?")
                        if eingabe:
                            if eingabe == "J":
                                neue_einnahme: Einnahme = Einnahme(betrag, kategorie, beschreibung)
                                haushaltsbuch.einnahme_hinzufügen(neue_einnahme)
                                speichern(haushaltsbuch)
                                done = True
                                pointer = PointingAt.MainMenu.value
                                render_success_message("Einnahme wurde erfolgreich gebucht")

                            else:
                                done = True
                                pointer = PointingAt.MainMenu.value
                                render_information_message("Vorgang erfolgreich abgebrochen")

                        else:
                            render_error_message("Ungültige Eingabe")
        
        case PointingAt.AusgabenErfassen.value:
            clear_ui()
            betrag: float = 0
            kategorie: Kategorie = None
            beschreibung: str = ""
            steps: int = 0
            done: bool = False

            while not done:
                match steps:

                    case 0:
                        eingabe: float = input_betrag("Gib den Betrag deiner Ausgabe an. \n> ")
                        if eingabe:
                            betrag = eingabe

                            steps += 1
                        else:
                            render_error_message("Eingegebener Betrag ungültig")

                    case 1:
                        haushaltsbuch.kategorien_anzeigen()
                        eingabe: str = input("Gib die Kategorie deiner Ausgabe an oder erstelle sie \n> ")
                        if eingabe.strip():
                            haushaltsbuch.kategorie_hinzufügen(eingabe)
                            kategorie = Kategorie(eingabe)

                            steps += 1
                        else:
                            render_error_message("Es muss eine Kategorie angegeben werden")

                    case 2:
                        eingabe: str = input("Gib eine Beschreibung für deine Ausgabe an (optional) \n> ")
                        beschreibung = eingabe.strip()

                        steps += 1

                    case 3:
                        clear_ui()
                        print(f"Betrag: {betrag:.02f}€")
                        print(f"Kategorie: {kategorie.bezeichnung}")
                        print(f"Beschreibung: {beschreibung}")
                        eingabe = input_yes_no("Diese Ausgabe buchen?")
                        if eingabe:
                            if eingabe == "J":
                                neue_ausgabe: Ausgabe = Ausgabe(betrag * (-1), kategorie, beschreibung)
                                haushaltsbuch.ausgabe_hinzufügen(neue_ausgabe)
                                speichern(haushaltsbuch)

                                over_budget, budget, amount = haushaltsbuch.is_over_budget(kategorie.bezeichnung)
                                if over_budget:
                                    render_information_message(f"Dein Budget für {kategorie.bezeichnung} von {budget:.02f}€ ist um {amount:.02f}€ überschritten")

                                done = True
                                pointer = PointingAt.MainMenu.value
                                render_success_message("Ausgabe wurde erfolgreich gebucht")

                            else:
                                done = True
                                pointer = PointingAt.MainMenu.value
                                render_information_message("Vorgang erfolgreich abgebrochen")

                        else:
                            render_error_message("Ungültige Eingabe")


        case PointingAt.EinnahmenAnzeigen.value:
            clear_ui()
            einnahmen: list = haushaltsbuch.einnahmen

            if len(einnahmen) == 0:
                print("\nKeine Einnahmen im System\n")
            else:
                print("ID / Datum / Betrag / Kategorie / Beschreibung")
                for i in range(len(einnahmen)):
                    print(f"[{i+1}] / {einnahmen[i]}")

            eingabe = input("\n\nGebe del <id> ein um einen Eintrag zu löschen. Enter zum zurückkehren in das Hauptmenu \n> ").strip()
            if eingabe.strip():
                splitted_eingabe = eingabe.split()
                try:
                    if (splitted_eingabe[0].upper() == "DEL") and int(splitted_eingabe[1]) <= len(einnahmen) and int(splitted_eingabe[1]) > 0:
                            haushaltsbuch.einnahme_entfernen(int(splitted_eingabe[1])-1)
                            speichern(haushaltsbuch)
                            render_success_message("Einnahme erfolgreich gelöscht.")
                    else:
                        raise Exception
                except:
                    render_error_message("Ungültige Eingabe")

            else:
                pointer = PointingAt.MainMenu.value


        case PointingAt.AusgabenAnzeigen.value:
            clear_ui()
            ausgaben: list = haushaltsbuch.ausgaben

            if len(ausgaben) == 0:
                print("\nKeine Ausgaben im System\n")
            else:
                print("ID / Datum / Betrag / Kategorie / Beschreibung")
                for i in range(len(ausgaben)):
                    print(f"[{i+1}] / {ausgaben[i]}")

            eingabe = input("\n\nGebe del <id> ein um einen Eintrag zu löschen. Enter zum zurückkehren in das Hauptmenu \n> ").strip()
            if eingabe.strip():
                splitted_eingabe = eingabe.split()
                try:
                    if (splitted_eingabe[0].upper() == "DEL") and (int(splitted_eingabe[1]) <= len(ausgaben) and int(splitted_eingabe[1]) > 0):
                            haushaltsbuch.ausgabe_entfernen(int(splitted_eingabe[1])-1)
                            speichern(haushaltsbuch)
                            render_success_message("Ausgabe erfolgreich gelöscht")
                    else:
                        raise Exception
                except:
                    render_error_message("Ungültige Eingabe")

            else:
                pointer = PointingAt.MainMenu.value


        case PointingAt.KategorienAnzeigen.value:
            clear_ui()
            kategorien: list[Kategorie] = haushaltsbuch.kategorien

            if len(kategorien) == 0:
                print("\nKeine Kategorien im System\n")
            else:
                print("ID / Bezeichnung / Budget")
                for i in range(len(kategorien)):
                    print(f"[{i+1}] / {kategorien[i]}")

            eingabe = input("\n\nGebe del <id> ein um eine Kategorie zu löschen " \
            "\nGebe select <id> budget <budget> ein um ein Budget zu setzen " \
            "\nGebe select <id> budget remove ein um ein Budget zu entfernen \nEnter zum zurückkehren in das Hauptmenu \n> ")

            if eingabe.strip():
                splitted_eingabe = eingabe.split()
                try:
                    if int(splitted_eingabe[1]) > 0: 
                        match splitted_eingabe[0].upper():

                            case "DEL":
                                haushaltsbuch.kategorie_entfernen(int(splitted_eingabe[1])-1)
                                speichern(haushaltsbuch)
                                render_success_message("Kategorie erfolgreich gelöscht")

                            case "SELECT":
                                if splitted_eingabe[2].upper() == "BUDGET":
                                    if splitted_eingabe[3].upper() == "REMOVE":

                                        kategorien[int(splitted_eingabe[1])-1].budget = 0
                                        haushaltsbuch.set_budget_for_categories(kategorien[int(splitted_eingabe[1])-1].bezeichnung, 0)
                                        
                                        speichern(haushaltsbuch)
                                        render_success_message("Budget erfolgreich entfernt")
                                    elif float(splitted_eingabe[3]) >= 0.01:

                                        kategorien[int(splitted_eingabe[1])-1].budget = float(splitted_eingabe[3])
                                        haushaltsbuch.set_budget_for_categories(kategorien[int(splitted_eingabe[1])-1].bezeichnung, float(splitted_eingabe[3]))
                                        
                                        speichern(haushaltsbuch)
                                        render_success_message(f"Budget erfolgreich auf {splitted_eingabe[3]} gesetzt")
                                    else:
                                        raise Exception

                            case _:
                                raise Exception
                    else:
                        raise Exception

                except:
                    render_error_message("Ungültige Eingabe")
    

            else:
                pointer = PointingAt.MainMenu.value

        case PointingAt.MonatsberichtAnzeigen.value:
            clear_ui()
            haushaltsbuch.monatsbericht_ausgeben()

            done: bool = False

            while not done:
                eingabe = input(
                    "\n[0] Vorheriger Monat"
                    "\n[1] Nächster Monat"
                    "\n[2] Monat auswählen"
                    "\n[Enter] Hauptmenü\n"
                 )
                match eingabe:
                    case "0":
                        clear_ui()
                        haushaltsbuch.monatsbericht.vorheriger_monat()
                        haushaltsbuch.monatsbericht.bericht_anzeigen()

                    case "1":
                        clear_ui()
                        haushaltsbuch.monatsbericht.naechster_monat()
                        haushaltsbuch.monatsbericht.bericht_anzeigen()

                    case "2":
                        clear_ui()
                        eingabe = input("Monat/Jahr ändern (MM/YYYY) \n> ")
                        try:
                            month, year = eingabe.split("/")

                            month = int(month)
                            year = int(year)

                            if month >= 1 and month <= 12 and year <= 9999 and year >= 1:
                                haushaltsbuch.monatsbericht.zeitraum_aendern(month,year)
                                clear_ui()
                                haushaltsbuch.monatsbericht.bericht_anzeigen()
                            else:
                                raise ValueError # Raises Error if m or y out of range
                        except ValueError: #handles invalid input and raised value errors
                            render_error_message("Ungültige Eingabe") 

                    case "":
                        done = True

                    case _:

                        render_error_message("Ungültige Eingabe")

            pointer = PointingAt.MainMenu.value
        
        
                        
