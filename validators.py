from datetime import datetime

def validate_tickets(data):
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