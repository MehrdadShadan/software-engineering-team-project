"""Fill the database with demo data (admin, customer and some cars).

Run AFTER the migrations:
    alembic upgrade head
    python -m app.seed

Running it twice is safe: existing records are skipped.
"""

from decimal import Decimal

from sqlalchemy import select

from app import models
from app.database import SessionLocal
from app.security import hash_password

DEMO_USERS = [
    {"email": "admin@carrental.com", "full_name": "Fleet Admin", "password": "Admin123!", "role": "admin"},
    {
        "email": "customer@carrental.com",
        "full_name": "Demo Customer",
        "password": "Customer123!",
        "role": "customer",
    },
]

DEMO_CARS = [
    ("Toyota", "Yaris", 2022, "EL 10001", "economy", "manual", 5, "120.00"),
    ("Skoda", "Fabia", 2021, "EL 10002", "economy", "manual", 5, "110.00"),
    ("Volkswagen", "Golf", 2023, "EL 10003", "compact", "automatic", 5, "170.00"),
    ("Toyota", "Corolla", 2023, "EL 10004", "compact", "automatic", 5, "180.00"),
    ("Kia", "Sportage", 2022, "EL 10005", "suv", "automatic", 5, "250.00"),
    ("Dacia", "Duster", 2021, "EL 10006", "suv", "manual", 5, "190.00"),
    ("Ford", "Transit Custom", 2022, "EL 10007", "van", "manual", 9, "300.00"),
    ("BMW", "5 Series", 2024, "EL 10008", "luxury", "automatic", 5, "450.00"),
    ("Hyundai", "i10", 2024, "EL 10009", "economy", "automatic", 4, "130.00"),
    ("Mercedes-Benz", "C-Class", 2023, "EL 10010", "luxury", "automatic", 5, "420.00"),
    ("Renault", "Trafic", 2022, "EL 10011", "van", "manual", 9, "320.00"),
    ("Volvo", "XC60", 2024, "EL 10012", "suv", "automatic", 5, "390.00"),
]


def seed() -> None:
    db = SessionLocal()
    try:
        for data in DEMO_USERS:
            exists = db.scalars(select(models.User).where(models.User.email == data["email"])).first()
            if not exists:
                db.add(
                    models.User(
                        email=data["email"],
                        full_name=data["full_name"],
                        hashed_password=hash_password(data["password"]),
                        role=data["role"],
                    )
                )

        for brand, model, year, plate, category, transmission, seats, price in DEMO_CARS:
            exists = db.scalars(select(models.Car).where(models.Car.license_plate == plate)).first()
            if not exists:
                db.add(
                    models.Car(
                        brand=brand,
                        model=model,
                        year=year,
                        license_plate=plate,
                        category=category,
                        transmission=transmission,
                        seats=seats,
                        daily_price=Decimal(price),
                        is_active=True,
                    )
                )
        db.commit()
        print("Seed data inserted (existing records were skipped).")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
