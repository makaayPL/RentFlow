"""Punkt wejścia do aplikacji RentFlow."""

from borrowers import find_borrower_by_id, get_borrower_name, load_borrowers
from equipment import (
    display_equipment,
    find_equipment_by_id,
    load_equipment,
    save_equipment,
)
from rentals import (
    add_rental,
    build_rental_report,
    create_rental,
    display_rental_list,
    find_rental_by_id,
    format_rental_details,
    format_rental_report,
    load_rentals,
    return_rental,
    save_rentals,
)
from time_utils import get_today
from validation import is_valid_identifier, parse_positive_integer


def show_menu():
    print("\n" + "=" * 44)
    print("               RENTFLOW")
    print("     System wypożyczeń sprzętu uczelni")
    print("=" * 44)
    print("1. Lista wypożyczeń")
    print("2. Szczegóły wypożyczenia")
    print("3. Nowe wypożyczenie")
    print("4. Zwrot sprzętu")
    print("5. Raport")
    print("0. Zakończ")
    print("-" * 44)


def show_section(title, width=84):
    """Wyświetla spójny nagłówek sekcji."""
    print(f"\n{title}")
    print("=" * width)


def ask_rental_id():
    """Pobiera ID wypożyczenia i sprawdza jego format."""
    rental_id = input("Podaj ID wypożyczenia: ").strip()
    if not is_valid_identifier(rental_id, "REN"):
        print("ID wypożyczenia powinno mieć format REN-0001.\n")
        return None
    return rental_id.upper()


def handle_rental_list():
    """Obsługuje wyświetlanie listy wypożyczeń."""
    show_section("LISTA WYPOŻYCZEŃ")
    display_rental_list(load_rentals(), load_borrowers(), load_equipment(), get_today())


def handle_rental_details():
    """Obsługuje wyświetlanie szczegółów wypożyczenia."""
    rental_id = ask_rental_id()
    if rental_id is None:
        return

    rental = find_rental_by_id(load_rentals(), rental_id)
    if rental is None:
        print(f"Nie znaleziono wypożyczenia {rental_id}.\n")
        return

    borrower = find_borrower_by_id(load_borrowers(), rental["borrower_id"])
    item = find_equipment_by_id(load_equipment(), rental["equipment_id"])
    show_section("SZCZEGÓŁY WYPOŻYCZENIA", 50)
    print(format_rental_details(rental, borrower, item, get_today()))


def handle_new_rental():
    """Obsługuje utworzenie nowego wypożyczenia."""
    borrowers = load_borrowers()
    equipment = load_equipment()
    rentals = load_rentals()

    show_section("NOWE WYPOŻYCZENIE", 62)
    for borrower in borrowers:
        print(f'{borrower["id"]:<9} {get_borrower_name(borrower)}')
    borrower = find_borrower_by_id(borrowers, input("\nPodaj ID osoby: "))
    if borrower is None:
        print("Nie ma takiej osoby.\n")
        return

    print()
    display_equipment(equipment, only_available=True)
    item = find_equipment_by_id(equipment, input("\nPodaj ID sprzętu: "))
    if item is None:
        print("Nie ma takiego sprzętu.\n")
        return

    try:
        days = parse_positive_integer(input("Liczba dni (1-14): "), "Liczba dni")
        rental = create_rental(rentals, borrower["id"], item, days, get_today())
    except ValueError as error:
        print(f"{error}\n")
        return

    add_rental(rentals, rental, item)
    save_rentals(rentals)
    save_equipment(equipment)
    print(f'Utworzono wypożyczenie {rental["id"]}, termin zwrotu: {rental["due_date"]}.\n')


def handle_return():
    """Obsługuje zwrot sprzętu."""
    rental_id = ask_rental_id()
    if rental_id is None:
        return

    rentals = load_rentals()
    equipment = load_equipment()
    rental = find_rental_by_id(rentals, rental_id)
    if rental is None:
        print(f"Nie znaleziono wypożyczenia {rental_id}.\n")
        return

    item = find_equipment_by_id(equipment, rental["equipment_id"])
    try:
        return_rental(rental, item, get_today())
    except ValueError as error:
        print(f"{error}\n")
        return

    save_rentals(rentals)
    save_equipment(equipment)
    print(f"Zarejestrowano zwrot {rental_id}.\n")


def handle_report():
    """Wyświetla raport wypożyczeń."""
    show_section("RAPORT", 40)
    print(format_rental_report(build_rental_report(load_rentals(), get_today())))


def main():
    handlers = {
        "1": handle_rental_list,
        "2": handle_rental_details,
        "3": handle_new_rental,
        "4": handle_return,
        "5": handle_report,
    }
    while True:
        show_menu()
        choice = input("Wybierz opcję: ").strip()
        if choice == "0":
            print("Do widzenia.")
            break
        handler = handlers.get(choice)
        if handler is None:
            print("Nieznana opcja.")
            continue
        try:
            handler()
        except RuntimeError as error:
            print(f"Błąd danych: {error}\n")


if __name__ == "__main__":
    main()
