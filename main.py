import json
import os
from datetime import datetime

#listy nazw

priority_names = {
    "1": "Niski",
    "2": "Średni",
    "3": "Wysoki"
}

status_names = {
    "open": "Otwarte",
    "in_progress": "W trakcie",
    "closed": "Zamknięte"
}


# ======== ALL FUNCTIONS ========
# ==== main menu ====
def main_menu():

    print("\n========================")
    print(" IT TICKET MANAGER")
    print("========================\n")

    print("[1] Dodaj zgłoszenie")
    print("[2] Wyświetl zgłoszenia")
    print("[3] Zmień status zgłoszenia")
    print("[4] Wyszukaj zgłoszenie")
    print("[5] Usuń zgłoszenie")
    print("[6] Statystyki\n")

    print("[0] Zakończ program")

    print("========================\n")

    choice = input("Wybierz opcję: ").strip()
    return choice


# ==== add ticket ====
def add_ticket(tickets):
    while True:
        title = input("Jaki typ problemu chcesz zgłosić?: ").strip()

        if title:
            break
        else:
            print("\nTytuł nie może być pusty.\n")

    while True:
        description = input("Opisz krótko problem: ").strip()

        if description:
            break
        else:
            print("\nOpis nie może być pusty.\n")

    while True:
        print("\nWybierz priorytet:")
        print("[1] Niski")
        print("[2] Średni")
        print("[3] Wysoki\n")

        priority = input("Priorytet: ").lower().strip()

        if priority in ("1", "2", "3"):
            break
        else:
            print("\nBłędny wybór. Wybierz ponownie.\n")

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ticket_data = {
        "id": generate_id(tickets),
        "title": title,
        "desc": description,
        "priority": priority,
        "status": "open",
        "created_at": created_at,
    }
    return ticket_data


def cleanup_temp_file():
    try:
        if os.path.exists("tickets.tmp"):
            os.remove("tickets.tmp")
    except OSError as e:
        print(f"Błąd usuwania pliku tymczasowego: {e}")


# ==== save tickets ====
def save_tickets(tickets):
    try:
        with open("tickets.tmp", "w", encoding="utf-8") as file:
            json.dump(tickets, file, indent=4, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())
        os.replace("tickets.tmp", "tickets.json")

    except PermissionError:
        print("Błąd: brak uprawnień do zapisu pliku.")
        cleanup_temp_file()
        return False

    except OSError as e:
        print(f"Błąd zapisu pliku: {e}")
        cleanup_temp_file()
        return False

    if os.name == "posix":
        try:
            dir_fd = os.open(".", os.O_RDONLY | os.O_DIRECTORY)

            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)

        except OSError as e:
            print(f"Ostrzeżenie: błąd synchronizacji katalogu: {e}")

    return True


# ==== load tickets ====
def load_tickets():
    if os.path.exists("tickets.json"):
        try:
            with open("tickets.json", "r", encoding="utf-8") as file:
                data = json.load(file)
                if not isinstance(data, list):
                    print("Niepoprawna struktura pliku JSON.")
                    raise SystemExit(1)

                required_keys = {
                    "id", "title", "desc", "priority", "status", "created_at"
                }

                seen_ids = set()

                for ticket in data:
                    if not isinstance(ticket, dict):
                        print("Błąd: każde zgłoszenie w pliku musi być słownikiem.")
                        raise SystemExit(1)
                    if not required_keys.issubset(ticket):
                        print("Błąd: w zgłoszeniu brakuje wymaganych kluczy.")
                        raise SystemExit(1)

                    # data validation
                    if type(ticket["id"]) is not int or ticket["id"] <= 0:
                        print("Błąd: ID zgłoszenia musi być dodatnią liczbą całkowitą.")
                        raise SystemExit(1)
                    if ticket["id"] in seen_ids:
                        print("Błąd: Powtarzające się id.")
                        raise SystemExit(1)

                    seen_ids.add(ticket["id"])

                    if not isinstance(ticket["title"], str) or not ticket["title"].strip():
                        print("Błąd: tytuł zgłoszenia musi być niepustym ciągiem znaków.")
                        raise SystemExit(1)

                    if not isinstance(ticket["desc"], str) or not ticket["desc"].strip():
                        print("Błąd: opis zgłoszenia musi być niepustym ciągiem znaków.")
                        raise SystemExit(1)

                    if ticket["priority"] not in ("1", "2", "3"):
                        print("Błąd: priorytet zgłoszenia musi mieć wartość 1, 2 albo 3.")
                        raise SystemExit(1)

                    if ticket["status"] not in ("open", "in_progress", "closed"):
                        print("Błąd: niedozwolona wartość statusu zgłoszenia.")
                        raise SystemExit(1)

                    if not isinstance(ticket["created_at"], str):
                        print("Błąd: data utworzenia zgłoszenia musi być ciągiem znaków.")
                        raise SystemExit(1)
                    try:
                        datetime.strptime(ticket["created_at"], "%Y-%m-%d %H:%M:%S")
                    except ValueError:
                        print("Błąd: niepoprawna data.")
                        raise SystemExit(1)

                return data

        except json.JSONDecodeError:
            print("Błąd: Uszkodzony lub pusty plik JSON.")
            raise SystemExit(1)
        except PermissionError:
            print("Błąd: brak uprawnień do odczytu.")
            raise SystemExit(1)
        except UnicodeDecodeError:
            print("Błąd: niepoprawne kodowanie pliku.")
            raise SystemExit(1)
        except OSError as e:
            print(f"Błąd odczytu pliku JSON: {e}")
            raise SystemExit(1)
    else:
        return []


# ==== generate id ====
def generate_id(tickets):
    ids: list[int] = []
    if not tickets:
        return 1
    for ticket in tickets:
        ids.append(ticket["id"])
    new_id = max(ids) + 1
    return new_id


# ==== show tickets ====
def show_tickets(tickets):
    if not tickets:
        print("\nLista jest pusta.")
        return

    print("\n========================")
    print("     LISTA ZGŁOSZEŃ")
    print("========================\n")

    for ticket in tickets:
        print("ID: ", ticket["id"])
        print("Tytuł:", ticket["title"])
        print("Opis:", ticket["desc"])
        print("Priorytet: ", priority_names[ticket["priority"]])
        print("Status: ", status_names[ticket["status"]])
        print("Data: ", ticket["created_at"])
        print("\n========================")


# ==== change status ====
def change_status(tickets):
    if not tickets:
        print("\nLista jest pusta.")
        return

    show_tickets(tickets)

    print("\nWpisz 0 aby wrócić do menu głównego.\n")

    while True:
        target_id = input("\nPodaj ID zgłoszenia które chcesz edytować: ").strip()

        if target_id == "0":
            return

        for ticket in tickets:
            if str(ticket["id"]) == target_id:
                print("\nZnaleziono zgłoszenie!\n")
                print("Tytuł: ", ticket["title"])

                current_status = ticket["status"]
                print("Aktualny status: ", status_names[ticket["status"]], "\n")

                print("Wybierz nowy status:")
                print("[1] Otwarte")
                print("[2] W trakcie")
                print("[3] Zamknięte\n")
                print("[0] Wyjdź")

                while True:
                    status_choice = input("Wybór: ").strip()

                    if status_choice == "1":
                        ticket["status"] = "open"
                        break

                    elif status_choice == "2":
                        ticket["status"] = "in_progress"
                        break

                    elif status_choice == "3":
                        ticket["status"] = "closed"
                        break

                    elif status_choice == "0":
                        return
                    else:
                        print("\nNiepoprawny wybór. Spróbuj ponownie.\n")
                        continue

                if save_tickets(tickets):
                    print("\nPomyślnie zmieniono status!")
                    return
                else:
                    print("Nie udało się zmienić statusu.")
                    ticket["status"] = current_status
                    return

        else:
            print("\nNie ma takiego zgłoszenia.\n")
            continue


# ==== search tickets ====
def search_tickets(tickets):
    if not tickets:
        print("\nLista jest pusta.")
        return
    query = input("\nWpisz wyszukiwaną frazę: ").lower().strip()
    if not query:
        print("\nNie wpisano żadnej frazy.")
        return
    results = []
    for ticket in tickets:
        if query in ticket["title"].lower() or query in ticket["desc"].lower():
            results.append(ticket)
    if not results:
        print("\nNie znaleziono frazy.")
        return
    print("\nZnalezione zgłoszenia:", len(results))
    show_tickets(results)


# ==== delete ticket ====
def delete_ticket(tickets):
    if not tickets:
        print("\nLista jest pusta.")
        return

    show_tickets(tickets)

    delete_id = input("\nPodaj ID zgłoszenia do usunięcia: ").strip()
    for ticket in tickets:
        if delete_id == str(ticket["id"]):
            show_tickets([ticket])

            while True:
                confirmation = input("\nCzy jesteś pewien że chcesz usunąć to zgłoszenie? (t/n): ").lower().strip()
                if confirmation == "t" or confirmation == "tak":
                    index = tickets.index(ticket)
                    tickets.remove(ticket)
                    if save_tickets(tickets):
                        print("\nPomyślnie usunięto zgłoszenie!")
                    else:
                        tickets.insert(index, ticket)
                        print("\nNie udało się usunąć zgłoszenia.")

                    return

                elif confirmation == "n" or confirmation == "nie":
                    return
                else:
                    print("\nBłędna odpowiedź. Spróbuj ponownie.")

    else:
        print("\nNie znaleziono takiego ID.")


# ==== show statistics ====
def show_statistics(tickets):
    if not tickets:
        print("\nLista jest pusta.")
        return

    open_count = 0
    in_progress_count = 0
    closed_count = 0

    high_count = 0
    medium_count = 0
    low_count = 0

    for ticket in tickets:
        if ticket["status"] == "open":
            open_count += 1
        elif ticket["status"] == "in_progress":
            in_progress_count += 1
        elif ticket["status"] == "closed":
            closed_count += 1

        if ticket["priority"] == "1":
            low_count += 1
        elif ticket["priority"] == "2":
            medium_count += 1
        elif ticket["priority"] == "3":
            high_count += 1

    print("\n========================")
    print("       STATYSTYKI")
    print("========================\n")

    print("Wszystkie zgłoszenia: ", len(tickets), "\n")

    print("Statusy:")

    print("Otwarte: ", open_count)
    print("W trakcie: ", in_progress_count)
    print("Zamknięte: ", closed_count, "\n")

    print("Priorytety:")

    print("Niski: ", low_count)
    print("Średni: ", medium_count)
    print("Wysoki: ", high_count, "\n")

    closed_percentage = (closed_count / len(tickets)) * 100
    closed_percentage = round(closed_percentage, 2)

    print(f"Procent zamkniętych zgłoszeń: {closed_percentage}%")

def main():
    # ==== tickets list loaded from file ====
    tickets = load_tickets()

    # ==== main menu loop ====
    while True:
        choice = main_menu()

        if choice == "1":
            ticket = add_ticket(tickets)
            tickets.append(ticket)
            if save_tickets(tickets):
                print("Pomyślnie zapisano zgłoszenia!")
            else:
                print("Nie udało się zapisać zgłoszeń.")
                tickets.remove(ticket)

        elif choice == "0":
            break

        elif choice == "2":
            show_tickets(tickets)

        elif choice == "3":
            change_status(tickets)

        elif choice == "4":
            search_tickets(tickets)

        elif choice == "5":
            delete_ticket(tickets)

        elif choice == "6":
            show_statistics(tickets)

        else:
            print("\nBłędny wybór. Spróbuj ponownie.")

if __name__ == "__main__":
    main()