"""Unit tests for pure business-rule functions (no API, no HTTP)."""

from datetime import date
from decimal import Decimal

import pytest

from app.rental_rules import calculate_rental_days, calculate_total_price, date_ranges_overlap
from app.security import create_access_token, hash_password, verify_password


def test_rental_days_counts_nights():
    assert calculate_rental_days(date(2026, 3, 10), date(2026, 3, 13)) == 3


def test_rental_days_minimum_one_day():
    assert calculate_rental_days(date(2026, 3, 10), date(2026, 3, 11)) == 1


def test_rental_days_rejects_same_or_earlier_end_date():
    with pytest.raises(ValueError):
        calculate_rental_days(date(2026, 3, 10), date(2026, 3, 10))
    with pytest.raises(ValueError):
        calculate_rental_days(date(2026, 3, 10), date(2026, 3, 5))


def test_total_price_is_days_times_daily_price():
    assert calculate_total_price(Decimal("150.00"), date(2026, 3, 10), date(2026, 3, 13)) == Decimal("450.00")


def test_total_price_keeps_two_decimal_places():
    assert calculate_total_price(Decimal("99.99"), date(2026, 3, 1), date(2026, 3, 4)) == Decimal("299.97")


@pytest.mark.parametrize(
    "a_start, a_end, b_start, b_end, expected",
    [
        (date(2026, 1, 1), date(2026, 1, 5), date(2026, 1, 3), date(2026, 1, 8), True),  # partial overlap
        (date(2026, 1, 1), date(2026, 1, 10), date(2026, 1, 3), date(2026, 1, 5), True),  # inside
        (date(2026, 1, 1), date(2026, 1, 5), date(2026, 1, 5), date(2026, 1, 8), False),  # back-to-back
        (date(2026, 1, 1), date(2026, 1, 5), date(2026, 1, 6), date(2026, 1, 8), False),  # separate
    ],
)
def test_date_ranges_overlap(a_start, a_end, b_start, b_end, expected):
    assert date_ranges_overlap(a_start, a_end, b_start, b_end) is expected


def test_password_hash_is_not_plain_text_and_verifies():
    hashed = hash_password("MySecret123")
    assert hashed != "MySecret123"
    assert verify_password("MySecret123", hashed) is True
    assert verify_password("WrongPassword", hashed) is False


def test_access_token_is_created():
    token = create_access_token(user_id=1)
    assert isinstance(token, str) and token.count(".") == 2  # JWT = header.payload.signature
