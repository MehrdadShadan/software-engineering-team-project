"""Shared test setup.

Every test gets a fresh, empty in-memory SQLite database, so tests never touch
the real car_rental.db file and do not affect each other.
"""

from datetime import date, timedelta
from decimal import Decimal

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models
from app.database import Base, get_db
from app.main import app
from app.security import hash_password


@pytest.fixture()
def db_session():
    engine = create_engine(
        "sqlite://",  # in-memory database
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,  # keep one connection so the in-memory DB survives
    )

    @event.listens_for(engine, "connect")
    def _fk_on(dbapi_connection, _record):
        dbapi_connection.execute("PRAGMA foreign_keys=ON")

    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = TestingSession()
    try:
        yield session
    finally:
        session.close()
        engine.dispose()


@pytest.fixture()
def client(db_session):
    """API client whose requests use the test database instead of the real one."""

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def _create_user(db_session, email, password, role):
    user = models.User(email=email, full_name="Test User", hashed_password=hash_password(password), role=role)
    db_session.add(user)
    db_session.commit()
    return user


def _login(client, email, password) -> dict:
    response = client.post("/auth/login", data={"username": email, "password": password})
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


@pytest.fixture()
def customer_headers(client, db_session):
    _create_user(db_session, "customer@test.com", "Customer123!", "customer")
    return _login(client, "customer@test.com", "Customer123!")


@pytest.fixture()
def other_customer_headers(client, db_session):
    _create_user(db_session, "other@test.com", "Other12345!", "customer")
    return _login(client, "other@test.com", "Other12345!")


@pytest.fixture()
def admin_headers(client, db_session):
    _create_user(db_session, "admin@test.com", "Admin123!", "admin")
    return _login(client, "admin@test.com", "Admin123!")


@pytest.fixture()
def car(db_session):
    car = models.Car(
        brand="Toyota",
        model="Corolla",
        year=2023,
        license_plate="EL 99999",
        category="compact",
        transmission="automatic",
        seats=5,
        daily_price=Decimal("150.00"),
        is_active=True,
    )
    db_session.add(car)
    db_session.commit()
    return car


def future(days: int) -> str:
    """Date N days from today as an ISO string, e.g. '2026-12-10'."""
    return (date.today() + timedelta(days=days)).isoformat()
