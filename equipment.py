"""Operacje na katalogu sprzętu."""

from storage import load_json, save_json


EQUIPMENT_FILE = "equipment.json"
CATEGORIES = ["LAPTOP", "PROJECTOR", "CAMERA", "AUDIO", "TABLET"]


def load_equipment():
    """Wczytuje cały katalog sprzętu."""
    return load_json(EQUIPMENT_FILE)


def save_equipment(equipment):
    """Zapisuje katalog sprzętu."""
    save_json(EQUIPMENT_FILE, equipment)


def find_equipment_by_id(equipment, equipment_id):
    """Zwraca egzemplarz sprzętu o podanym ID albo None."""
    normalized_id = equipment_id.strip().upper()
    for item in equipment:
        if item["id"] == normalized_id:
            return item
    return None


def get_available_equipment(equipment):
    """Zwraca sprzęt, który można teraz wypożyczyć."""
    return [item for item in equipment if item["available"]]


def display_equipment(equipment, only_available=False):
    """Wyświetla tabelę sprzętu."""
    items = get_available_equipment(equipment) if only_available else equipment
    if not items:
        print("Brak sprzętu do wyświetlenia.")
        return

    print(f'{"ID":<9} {"NAZWA":<32} {"KATEGORIA":<10} {"DOSTĘPNY":<8}')
    print("-" * 62)
    for item in items:
        available = "tak" if item["available"] else "nie"
        print(f'{item["id"]:<9} {item["name"]:<32} {item["category"]:<10} {available:<8}')
