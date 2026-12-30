from menu import main_menu
from storage import save_tickets, load_tickets
from tickets import add_ticket, show_tickets, change_status, search_tickets, delete_ticket
from ticket_statistics import show_statistics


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