"""Database integration tests: migrations and constraints on a real SQLite file."""

from datetime import date
from decimal import Decimal

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import IntegrityError

from app import models


def test_alembic_migrations_create_all_tables(tmp_path, monkeypatch):
    """Runs `alembic upgrade head` on an empty database file and checks the result."""
    db_url = f"sqlite:///{tmp_path / 'migration_test.db'}"
    # alembic/env.py reads DATABASE_URL from app.config, so we point it at a temporary file.
    # monkeypatch restores the original value after the test.
    monkeypatch.setattr("app.config.DATABASE_URL", db_url)

    command.upgrade(Config("alembic.ini"), "head")

    tables = set(inspect(create_engine(db_url)).get_table_names())
    assert {"users", "cars", "rentals", "alembic_version"} <= tables


def test_foreign_key_is_enforced(db_session):
    """A rental must point to an existing user and car."""
    db_session.add(
        models.Rental(
            user_id=12345,
            car_id=67890,
            start_date=date(2026, 5, 1),
            end_date=date(2026, 5, 3),
            total_price=Decimal("100.00"),
            status="booked",
        )
    )
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_check_constraint_rejects_negative_price(db_session):
    db_session.add(
        models.Car(
            brand="Bad",
            model="Car",
            year=2020,
            license_plate="NEG 1",
            category="economy",
            transmission="manual",
            seats=5,
            daily_price=Decimal("-5.00"),
        )
    )
    with pytest.raises(IntegrityError):
        db_session.commit()


def test_unique_email_constraint(db_session):
    db_session.add(models.User(email="same@test.com", full_name="A", hashed_password="x", role="customer"))
    db_session.commit()
    db_session.add(models.User(email="same@test.com", full_name="B", hashed_password="y", role="customer"))
    with pytest.raises(IntegrityError):
        db_session.commit()
