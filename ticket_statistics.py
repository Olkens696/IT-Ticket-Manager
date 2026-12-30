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