"""Rental (booking) endpoints."""

from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.rental_rules import calculate_total_price, is_car_available
from app.security import get_current_user, require_admin

router = APIRouter(prefix="/rentals", tags=["Rentals"])


def get_rental_or_404(db: Session, rental_id: int) -> models.Rental:
    rental = db.get(models.Rental, rental_id)
    if rental is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Rental not found")
    return rental


@router.post("", response_model=schemas.RentalRead, status_code=status.HTTP_201_CREATED)
def create_rental(
    rental_in: schemas.RentalCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """Book a car for a date range. The total price is calculated by the server."""
    if rental_in.start_date < date.today():
        raise HTTPException(status_code=422, detail="start_date cannot be in the past")
    if rental_in.end_date <= rental_in.start_date:
        raise HTTPException(status_code=422, detail="end_date must be after start_date")

    car = db.get(models.Car, rental_in.car_id)
    if car is None:
        raise HTTPException(status_code=404, detail="Car not found")
    if not car.is_active:
        raise HTTPException(status_code=409, detail="Car is not available for rent")
    if not is_car_available(db, car.id, rental_in.start_date, rental_in.end_date):
        raise HTTPException(status_code=409, detail="Car is already booked for these dates")

    rental = models.Rental(
        user_id=current_user.id,
        car_id=car.id,
        start_date=rental_in.start_date,
        end_date=rental_in.end_date,
        total_price=calculate_total_price(car.daily_price, rental_in.start_date, rental_in.end_date),
        status="booked",
    )
    db.add(rental)
    db.commit()
    db.refresh(rental)
    return rental


@router.get("/me", response_model=list[schemas.RentalRead])
def list_my_rentals(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """Rental history of the logged-in customer (newest first)."""
    query = (
        select(models.Rental)
        .where(models.Rental.user_id == current_user.id)
        .order_by(models.Rental.start_date.desc())
    )
    return db.scalars(query).all()


@router.get("", response_model=list[schemas.RentalRead])
def list_all_rentals(
    rental_status: str | None = None,
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin),
):
    """All rentals in the system (admin only), optionally filtered by status."""
    query = select(models.Rental).order_by(models.Rental.start_date.desc())
    if rental_status:
        query = query.where(models.Rental.status == rental_status)
    return db.scalars(query).all()


@router.get("/{rental_id}", response_model=schemas.RentalRead)
def get_rental(
    rental_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    rental = get_rental_or_404(db, rental_id)
    if rental.user_id != current_user.id and current_user.role != "admin":
        # 404 instead of 403, so customers can't discover other people's rental ids.
        raise HTTPException(status_code=404, detail="Rental not found")
    return rental


@router.patch("/{rental_id}/cancel", response_model=schemas.RentalRead)
def cancel_rental(
    rental_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """Cancel a booked rental. Customers can cancel their own; admins can cancel any."""
    rental = get_rental_or_404(db, rental_id)
    if rental.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=404, detail="Rental not found")
    if rental.status != "booked":
        raise HTTPException(status_code=409, detail=f"Cannot cancel a rental that is {rental.status}")
    rental.status = "cancelled"
    db.commit()
    db.refresh(rental)
    return rental


@router.patch("/{rental_id}/complete", response_model=schemas.RentalRead)
def complete_rental(
    rental_id: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin),
):
    """Mark a rental as completed when the car is returned (admin only)."""
    rental = get_rental_or_404(db, rental_id)
    if rental.status != "booked":
        raise HTTPException(status_code=409, detail=f"Cannot complete a rental that is {rental.status}")
    rental.status = "completed"
    db.commit()
    db.refresh(rental)
    return rental
