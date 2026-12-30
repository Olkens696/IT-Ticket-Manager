import json
import os

from validators import validate_tickets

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

            validate_tickets(data)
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
