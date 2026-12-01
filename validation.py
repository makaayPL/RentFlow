"""Proste reguły walidacji danych wejściowych."""

import re
from datetime import date


def require_text(value, field_name):
    """Zwraca tekst bez skrajnych spacji albo zgłasza błąd."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Pole {field_name} nie może być puste.")
    return value.strip()


def is_valid_identifier(value, prefix):
    """Sprawdza identyfikator, np. REN-0001 albo EQP-001."""
    if not isinstance(value, str):
        return False
    pattern = rf"{re.escape(prefix)}-\d{{3,4}}"
    return re.fullmatch(pattern, value.strip().upper()) is not None


def parse_positive_integer(value, field_name="Wartość"):
    """Zamienia tekst na dodatnią liczbę całkowitą."""
    try:
        number = int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{field_name} musi być liczbą całkowitą.") from error

    if number <= 0:
        raise ValueError(f"{field_name} musi być większa od zera.")
    return number


def require_choice(value, allowed_values, field_name="Wartość"):
    """Normalizuje i sprawdza wartość z zamkniętej listy."""
    normalized_value = require_text(value, field_name).upper()
    if normalized_value not in allowed_values:
        allowed = ", ".join(allowed_values)
        raise ValueError(f"{field_name} musi mieć jedną z wartości: {allowed}.")
    return normalized_value


def parse_iso_date(value):
    """Zamienia datę w formacie RRRR-MM-DD na obiekt date."""
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError("Data musi mieć format RRRR-MM-DD.") from error
