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