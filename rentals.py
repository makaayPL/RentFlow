"""Podstawowe operacje na wypożyczeniach."""

from datetime import timedelta

from borrowers import get_borrower_name
from storage import load_json, save_json
from validation import parse_iso_date


RENTALS_FILE = "rentals.json"
RENTAL_STATUSES = ["ACTIVE", "RETURNED"]
MAX_RENTAL_DAYS = 14


def load_rentals():
    """Wczytuje wszystkie wypożyczenia."""
    return load_json(RENTALS_FILE)


def save_rentals(rentals):
    """Zapisuje wszystkie wypożyczenia."""
    save_json(RENTALS_FILE, rentals)


def find_rental_by_id(rentals, rental_id):
    """Zwraca wypożyczenie o podanym ID albo None."""
    normalized_id = rental_id.strip().upper()
    for rental in rentals:
        if rental["id"] == normalized_id:
            return rental
    return None


def get_next_rental_id(rentals):
    """Wyznacza kolejny identyfikator w formacie REN-0001."""
    numbers = []
    for rental in rentals:
        try:
            numbers.append(int(rental["id"].split("-")[1]))
        except (KeyError, IndexError, ValueError):
            continue
    return f"REN-{max(numbers, default=0) + 1:04d}"


def create_rental(rentals, borrower_id, equipment_item, days, today):
    """Tworzy rekord nowego wypożyczenia."""
    if not equipment_item["available"]:
        raise ValueError("Ten sprzęt jest już wypożyczony.")
    if days < 1 or days > MAX_RENTAL_DAYS:
        raise ValueError(f"Wypożyczenie może trwać od 1 do {MAX_RENTAL_DAYS} dni.")

    return {
        "id": get_next_rental_id(rentals),
        "borrower_id": borrower_id,
        "equipment_id": equipment_item["id"],
        "start_date": today.isoformat(),
        "due_date": (today + timedelta(days=days)).isoformat(),
        "status": "ACTIVE",
        "returned_at": None,
    }


def add_rental(rentals, rental, equipment_item):
    """Dodaje wypożyczenie i oznacza sprzęt jako niedostępny."""
    rentals.append(rental)
    equipment_item["available"] = False


def is_overdue(rental, today):
    """Sprawdza, czy aktywne wypożyczenie przekroczyło termin zwrotu."""
    if rental["status"] != "ACTIVE":
        return False
    return parse_iso_date(rental["due_date"]) < today


def return_rental(rental, equipment_item, today):
    """Rejestruje zwrot sprzętu."""
    if rental["status"] == "RETURNED":
        raise ValueError("To wypożyczenie zostało już zakończone.")

    rental["status"] = "RETURNED"
    rental["returned_at"] = today.isoformat()
    equipment_item["available"] = True


def sort_rentals_by_due_date(rentals):
    """Zwraca wypożyczenia posortowane według terminu zwrotu."""
    return sorted(rentals, key=lambda rental: rental["due_date"])


def format_rental_summary(rental, borrower, equipment_item, today):
    """Buduje jeden wiersz tabeli wypożyczeń."""
    status = "OVERDUE" if is_overdue(rental, today) else rental["status"]
    borrower_name = get_borrower_name(borrower) if borrower else rental["borrower_id"]
    equipment_name = equipment_item["name"] if equipment_item else rental["equipment_id"]
    return (
        f'{rental["id"]:<10} {borrower_name:<22} {equipment_name:<28} '
        f'{rental["due_date"]:<11} {status:<9}'
    )


def display_rental_list(rentals, borrowers, equipment, today):
    """Wyświetla tabelę wszystkich wypożyczeń."""
    if not rentals:
        print("Brak wypożyczeń do wyświetlenia.")
        return

    borrower_index = {borrower["id"]: borrower for borrower in borrowers}
    equipment_index = {item["id"]: item for item in equipment}
    print(f'{"ID":<10} {"OSOBA":<22} {"SPRZĘT":<28} {"TERMIN":<11} {"STATUS":<9}')
    print("-" * 84)
    for rental in sort_rentals_by_due_date(rentals):
        print(
            format_rental_summary(
                rental,
                borrower_index.get(rental["borrower_id"]),
                equipment_index.get(rental["equipment_id"]),
                today,
            )
        )


def format_rental_details(rental, borrower, equipment_item, today):
    """Buduje wielowierszowy widok wypożyczenia."""
    status = "OVERDUE" if is_overdue(rental, today) else rental["status"]
    lines = [
        f'Wypożyczenie: {rental["id"]}',
        f"Status: {status}",
        f'Osoba: {get_borrower_name(borrower)} ({borrower["id"]})',
        f'Sprzęt: {equipment_item["name"]} ({equipment_item["id"]})',
        f'Data wypożyczenia: {rental["start_date"]}',
        f'Termin zwrotu: {rental["due_date"]}',
    ]
    if rental["returned_at"]:
        lines.append(f'Data zwrotu: {rental["returned_at"]}')
    return "\n".join(lines)


def build_rental_report(rentals, today):
    """Liczy wypożyczenia aktywne, przeterminowane i zakończone."""
    report = {"total": len(rentals), "active": 0, "overdue": 0, "returned": 0}
    for rental in rentals:
        if rental["status"] == "RETURNED":
            report["returned"] += 1
        elif rental["status"] == "ACTIVE":
            report["active"] += 1
            if rental["due_date"] < today.isoformat():
                report["overdue"] += 1
    return report


def format_rental_report(report):
    """Formatuje raport do wyświetlenia w konsoli."""
    return "\n".join(
        [
            f'Wszystkie wypożyczenia: {report["total"]}',
            f'Aktywne: {report["active"]}',
            f'  w tym po terminie: {report["overdue"]}',
            f'Zakończone: {report["returned"]}',
        ]
    )
