from datetime import date

import pytest

from rentals import (
    build_rental_report,
    create_rental,
    find_rental_by_id,
    get_next_rental_id,
    is_overdue,
    load_rentals,
    return_rental,
)


def make_rental(status="ACTIVE", due_date="2026-11-20"):
    return {
        "id": "REN-0100",
        "borrower_id": "BOR-001",
        "equipment_id": "EQP-001",
        "start_date": "2026-11-06",
        "due_date": due_date,
        "status": status,
        "returned_at": None,
    }


def test_finds_existing_rental():
    rental = find_rental_by_id(load_rentals(), "ren-0001")

    assert rental is not None
    assert rental["borrower_id"] == "BOR-001"


def test_generates_next_rental_id():
    assert get_next_rental_id([{"id": "REN-0009"}, {"id": "REN-0012"}]) == "REN-0013"


def test_creates_rental_with_due_date():
    item = {"id": "EQP-001", "available": True}

    rental = create_rental([], "BOR-001", item, 7, date(2026, 11, 2))

    assert rental["due_date"] == "2026-11-09"
    assert rental["status"] == "ACTIVE"


def test_rejects_unavailable_equipment():
    item = {"id": "EQP-001", "available": False}

    with pytest.raises(ValueError):
        create_rental([], "BOR-001", item, 7, date(2026, 11, 2))


def test_rental_is_not_overdue_on_due_date():
    assert not is_overdue(make_rental(due_date="2026-11-20"), date(2026, 11, 20))


def test_rental_is_overdue_after_due_date():
    assert is_overdue(make_rental(due_date="2026-11-20"), date(2026, 11, 21))


def test_return_marks_equipment_available():
    rental = make_rental()
    item = {"id": "EQP-001", "available": False}

    return_rental(rental, item, date(2026, 11, 18))

    assert rental["status"] == "RETURNED"
    assert item["available"] is True


def test_report_counts_overdue_rentals():
    rentals = [make_rental(due_date="2026-11-01"), make_rental(status="RETURNED")]

    report = build_rental_report(rentals, date(2026, 11, 10))

    assert report == {"total": 2, "active": 1, "overdue": 1, "returned": 1}
