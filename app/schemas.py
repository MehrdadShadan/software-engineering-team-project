"""Pydantic schemas: define and validate the JSON that the API receives and returns."""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Category = Literal["economy", "compact", "suv", "van", "luxury"]
Transmission = Literal["manual", "automatic"]


# ---------- Users / authentication ----------


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=100)
    # bcrypt only uses the first 72 bytes of a password, so we limit the length.
    password: str = Field(min_length=8, max_length=72)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: str
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Cars ----------


class CarBase(BaseModel):
    brand: str = Field(min_length=1, max_length=50, examples=["Toyota"])
    model: str = Field(min_length=1, max_length=50, examples=["Corolla"])
    year: int = Field(ge=1990, le=2030, examples=[2023])
    license_plate: str = Field(min_length=2, max_length=20, examples=["EL 12345"])
    category: Category
    transmission: Transmission
    seats: int = Field(ge=1, le=9, examples=[5])
    daily_price: Decimal = Field(gt=0, max_digits=10, decimal_places=2, examples=[150.00])


class CarCreate(CarBase):
    is_active: bool = True


class CarUpdate(BaseModel):
    """All fields optional: only the fields sent are changed (partial update)."""

    brand: str | None = Field(default=None, min_length=1, max_length=50)
    model: str | None = Field(default=None, min_length=1, max_length=50)
    year: int | None = Field(default=None, ge=1990, le=2030)
    license_plate: str | None = Field(default=None, min_length=2, max_length=20)
    category: Category | None = None
    transmission: Transmission | None = None
    seats: int | None = Field(default=None, ge=1, le=9)
    daily_price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    is_active: bool | None = None


class CarRead(CarBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool


# ---------- Rentals ----------


class RentalCreate(BaseModel):
    car_id: int
    start_date: date = Field(description="Pick-up date (YYYY-MM-DD)")
    end_date: date = Field(description="Return date (YYYY-MM-DD), must be after start_date")


class RentalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    car_id: int
    start_date: date
    end_date: date
    total_price: Decimal
    status: str
    created_at: datetime
    car: CarRead
