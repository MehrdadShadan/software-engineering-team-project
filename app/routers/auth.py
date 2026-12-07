"""Registration, login and current-user endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.security import create_access_token, get_current_user, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    """Create a new customer account."""
    email = user_in.email.lower()
    existing = db.scalars(select(models.User).where(models.User.email == email)).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")

    user = models.User(
        email=email,
        full_name=user_in.full_name.strip(),
        hashed_password=hash_password(user_in.password),
        role="customer",  # admins are never created through public registration
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Log in with email + password and receive a JWT access token.

    Uses the standard OAuth2 form (field name is `username`, but put the email there),
    so that the Swagger "Authorize" button works.
    """
    email = form_data.username.lower()
    user = db.scalars(select(models.User).where(models.User.email == email)).first()
    # Same error for "unknown email" and "wrong password", so attackers can't
    # find out which emails are registered.
    if user is None or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return schemas.Token(access_token=create_access_token(user.id))


@router.get("/me", response_model=schemas.UserRead)
def read_current_user(current_user: models.User = Depends(get_current_user)):
    """Return the profile of the logged-in user."""
    return current_user
