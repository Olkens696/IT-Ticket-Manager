from datetime import datetime

from storage import save_tickets
from constants import priority_names, status_names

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