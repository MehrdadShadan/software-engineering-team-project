"""Car fleet endpoints. Anyone can browse; only admins can change the fleet."""

from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.rental_rules import is_car_available
from app.security import require_admin

router = APIRouter(prefix="/cars", tags=["Cars"])


def get_car_or_404(db: Session, car_id: int) -> models.Car:
    car = db.get(models.Car, car_id)
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")
    return car


@router.get("", response_model=list[schemas.CarRead])
def list_cars(
    category: schemas.Category | None = None,
    transmission: schemas.Transmission | None = None,
    max_price: Decimal | None = Query(default=None, gt=0, description="Maximum daily price"),
    min_seats: int | None = Query(default=None, ge=1, le=9),
    db: Session = Depends(get_db),
):
    """List active cars, with optional filters."""
    query = select(models.Car).where(models.Car.is_active.is_(True))
    if category:
        query = query.where(models.Car.category == category)
    if transmission:
        query = query.where(models.Car.transmission == transmission)
    if max_price is not None:
        query = query.where(models.Car.daily_price <= max_price)
    if min_seats is not None:
        query = query.where(models.Car.seats >= min_seats)
    return db.scalars(query.order_by(models.Car.daily_price)).all()


@router.get("/available", response_model=list[schemas.CarRead])
def list_available_cars(
    start_date: date,
    end_date: date,
    category: schemas.Category | None = None,
    db: Session = Depends(get_db),
):
    """Cars that are free for the whole period [start_date, end_date)."""
    if end_date <= start_date:
        raise HTTPException(status_code=422, detail="end_date must be after start_date")

    query = select(models.Car).where(models.Car.is_active.is_(True))
    if category:
        query = query.where(models.Car.category == category)
    cars = db.scalars(query.order_by(models.Car.daily_price)).all()
    return [car for car in cars if is_car_available(db, car.id, start_date, end_date)]


@router.get("/{car_id}", response_model=schemas.CarRead)
def get_car(car_id: int, db: Session = Depends(get_db)):
    return get_car_or_404(db, car_id)


@router.post("", response_model=schemas.CarRead, status_code=status.HTTP_201_CREATED)
def create_car(
    car_in: schemas.CarCreate,
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin),
):
    """Add a car to the fleet (admin only)."""
    car = models.Car(**car_in.model_dump())
    car.license_plate = car.license_plate.upper()
    db.add(car)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="A car with this license plate already exists")
    db.refresh(car)
    return car


@router.put("/{car_id}", response_model=schemas.CarRead)
def update_car(
    car_id: int,
    car_in: schemas.CarUpdate,
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin),
):
    """Update a car (admin only). Only the fields that are sent are changed."""
    car = get_car_or_404(db, car_id)
    for field, value in car_in.model_dump(exclude_unset=True).items():
        if value is None:
            continue
        if field == "license_plate":
            value = value.upper()
        setattr(car, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="A car with this license plate already exists")
    db.refresh(car)
    return car


@router.delete("/{car_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_car(
    car_id: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin),
):
    """Delete a car (admin only).

    Cars with rental history cannot be deleted (we keep the history); set
    is_active=false instead to take them out of the fleet.
    """
    car = get_car_or_404(db, car_id)
    if car.rentals:
        raise HTTPException(
            status_code=409,
            detail="Car has rental history and cannot be deleted. Set is_active=false instead.",
        )
    db.delete(car)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
