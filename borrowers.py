"""Operacje na danych osób wypożyczających."""

from storage import load_json


BORROWERS_FILE = "borrowers.json"


def load_borrowers():
    """Wczytuje wszystkie osoby uprawnione do wypożyczeń."""
    return load_json(BORROWERS_FILE)


def find_borrower_by_id(borrowers, borrower_id):
    """Zwraca osobę o podanym ID albo None."""
    normalized_id = borrower_id.strip().upper()
    for borrower in borrowers:
        if borrower["id"] == normalized_id:
            return borrower
    return None


def get_borrower_name(borrower):
    """Buduje imię i nazwisko do prezentacji."""
    return f'{borrower["first_name"]} {borrower["last_name"]}'
