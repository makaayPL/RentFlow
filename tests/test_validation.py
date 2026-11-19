import pytest

from validation import is_valid_identifier, parse_positive_integer, require_choice


def test_accepts_valid_identifier():
    assert is_valid_identifier("ren-0001", "REN")


def test_rejects_identifier_with_wrong_prefix():
    assert not is_valid_identifier("EQP-001", "REN")


@pytest.mark.parametrize("value", ["0", "-3", "abc", ""])
def test_rejects_invalid_positive_integer(value):
    with pytest.raises(ValueError):
        parse_positive_integer(value)


def test_normalizes_choice():
    assert require_choice(" laptop ", ["LAPTOP", "CAMERA"]) == "LAPTOP"
