"""Entry point of the Car Rental API.

Run with:  uvicorn app.main:app --reload
Swagger UI: http://localhost:8000/docs
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.routers import auth, cars, rentals

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(
    title="Car Rental API",
    description=(
        "REST API for a car rental service: customers register, log in, browse cars "
        "and book them for a date range; administrators manage the fleet and rentals.\n\n"
        "**How to test protected endpoints:** click **Authorize**, enter your email "
        "as *username* and your password."
    ),
    version="0.1.0",
)

app.include_router(auth.router)
app.include_router(cars.router)
app.include_router(rentals.router)


@app.get("/health", tags=["System"])
def health_check():
    """Simple check that the server is running."""
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def home_page():
    """Small web page for using the app without Swagger."""
    return FileResponse(STATIC_DIR / "index.html")
