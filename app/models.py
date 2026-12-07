"""Database tables (SQLAlchemy ORM models).

Three tables:
- users   : customers and administrators
- cars    : the rental fleet
- rentals : a booking of one car by one user for a date range
"""

from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

# Allowed values, kept in one place so models, schemas and docs agree.
USER_ROLES = ("customer", "admin")
CAR_CATEGORIES = ("economy", "compact", "suv", "van", "luxury")
TRANSMISSIONS = ("manual", "automatic")
RENTAL_STATUSES = ("booked", "completed", "cancelled")


def _in_list(column: str, values: tuple[str, ...]) -> str:
    """Builds SQL like: role IN ('customer', 'admin')."""
    quoted = ", ".join(f"'{v}'" for v in values)
    return f"{column} IN ({quoted})"


class User(Base):
    __tablename__ = "users"
    __table_args__ = (CheckConstraint(_in_list("role", USER_ROLES), name="ck_users_role"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(100))
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default="customer")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # One user can have many rentals.
    rentals: Mapped[list["Rental"]] = relationship(back_populates="user")


class Car(Base):
    __tablename__ = "cars"
    __table_args__ = (
        CheckConstraint("daily_price > 0", name="ck_cars_daily_price_positive"),
        CheckConstraint("seats BETWEEN 1 AND 9", name="ck_cars_seats"),
        CheckConstraint(_in_list("category", CAR_CATEGORIES), name="ck_cars_category"),
        CheckConstraint(_in_list("transmission", TRANSMISSIONS), name="ck_cars_transmission"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    brand: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(50))
    year: Mapped[int] = mapped_column(Integer)
    license_plate: Mapped[str] = mapped_column(String(20), unique=True)
    category: Mapped[str] = mapped_column(String(20))
    transmission: Mapped[str] = mapped_column(String(20))
    seats: Mapped[int] = mapped_column(Integer)
    daily_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    # False = car is out of service (e.g. in repair) and cannot be rented.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # One car can appear in many rentals (at different times).
    rentals: Mapped[list["Rental"]] = relationship(back_populates="car")


class Rental(Base):
    __tablename__ = "rentals"
    __table_args__ = (
        CheckConstraint("end_date > start_date", name="ck_rentals_dates"),
        CheckConstraint("total_price >= 0", name="ck_rentals_total_price"),
        CheckConstraint(_in_list("status", RENTAL_STATUSES), name="ck_rentals_status"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("cars.id"), index=True)
    start_date: Mapped[date] = mapped_column(Date)  # pick-up day
    end_date: Mapped[date] = mapped_column(Date)  # return day (not charged)
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[str] = mapped_column(String(20), default="booked")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    user: Mapped[User] = relationship(back_populates="rentals")
    car: Mapped[Car] = relationship(back_populates="rentals")
