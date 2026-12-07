"""Business rules for rentals.

Kept separate from the API code so they can be unit-tested easily.
"""

from datetime import date
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models


def calculate_rental_days(start_date: date, end_date: date) -> int:
    """Number of charged days. The return day is not charged.

    Example: 10 March -> 13 March = 3 days.
    """
    days = (end_date - start_date).days
    if days < 1:
        raise ValueError("end_date must be after start_date")
    return days


def calculate_total_price(daily_price: Decimal, start_date: date, end_date: date) -> Decimal:
    """Total price = number of days x daily price, rounded to 2 decimal places."""
    days = calculate_rental_days(start_date, end_date)
    return (Decimal(daily_price) * days).quantize(Decimal("0.01"))


def date_ranges_overlap(start_a: date, end_a: date, start_b: date, end_b: date) -> bool:
    """True if two rental periods overlap.

    The end date is the return day, so a car returned on the 10th can be
    picked up by someone else on the 10th (no overlap).
    """
    return start_a < end_b and start_b < end_a


def is_car_available(
    db: Session,
    car_id: int,
    start_date: date,
    end_date: date,
    ignore_rental_id: int | None = None,
) -> bool:
    """A car is available if it has no *booked* rental that overlaps the period."""
    query = select(models.Rental).where(
        models.Rental.car_id == car_id,
        models.Rental.status == "booked",
        models.Rental.start_date < end_date,
        models.Rental.end_date > start_date,
    )
    if ignore_rental_id is not None:
        query = query.where(models.Rental.id != ignore_rental_id)
    return db.scalars(query).first() is None
