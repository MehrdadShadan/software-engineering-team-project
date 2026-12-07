# Testing

## 1. Test strategy

| Level | What we test | Tools | Files |
|---|---|---|---|
| **Unit tests** | Pure business rules: rental days, price calculation, date overlap, password hashing, JWT creation | pytest | `tests/test_rental_rules.py` |
| **API tests** | Every endpoint through HTTP: success **and** failure cases (401, 403, 404, 409, 422) | pytest + FastAPI `TestClient` | `tests/test_auth.py`, `tests/test_cars.py`, `tests/test_rentals.py` |
| **Database integration tests** | Alembic migrations on an empty database file; foreign key, CHECK and UNIQUE constraints | pytest + SQLAlchemy + Alembic | `tests/test_database.py` |
| **Authentication tests** | Register, login, wrong password, missing or forged token, admin-only endpoints | pytest | `tests/test_auth.py` + permission tests in the other files |
| **Static analysis (lint)** | Code style, unused imports, common bugs | Ruff | whole project |
| **Manual tests** | Swagger UI and web page during the demo | browser | - |

### Test isolation
Each test gets a **new, empty in-memory SQLite database** (`tests/conftest.py`). FastAPI's `get_db`
dependency is replaced (`app.dependency_overrides`) so that the tests never touch the real
`car_rental.db`, and tests cannot affect each other. Fixtures create a customer, a second customer, an
admin and a sample car, and log them in.

Dates in tests are relative to today (`future(3)` = today + 3 days), so the tests don't break as time
passes.

## 2. How to run the tests

```bash
# activate the virtual environment first (see README)
pytest                    # run all tests (verbose output is configured in pyproject.toml)
pytest tests/test_rentals.py            # one file
pytest -k double_booking                # tests whose name contains "double_booking"
ruff check .                            # lint
ruff format --check .                   # formatting check
```

The same commands run automatically in GitHub Actions on every push (see [DEVOPS.md](DEVOPS.md)).

## 3. Test results

Results below are from a **real local run on 7 December 2026** (Windows 11, Python 3.12.10):
**53 tests - 53 passed, 0 failed, 0 skipped.** Ruff: *All checks passed*.

> Note: pytest prints one warning, a deprecation notice from the Starlette test client about `httpx`.
> It comes from a library, not from our code, and does not affect the results.

<!-- generated from a real pytest run: 53 tests, failures=0, errors=0, skipped=0, time=23.223s -->
| Test ID | Description | Expected Result | Actual Result | Status | File |
|---|---|---|---|---|---|
| AUTH-01 | Register success | 201, role=customer, email lower-cased, no password in response | As expected | PASS | tests/test_auth.py |
| AUTH-02 | Register duplicate email returns 409 | 409 Conflict | As expected | PASS | tests/test_auth.py |
| AUTH-03 | Register invalid data returns 422 | 422 validation error | As expected | PASS | tests/test_auth.py |
| AUTH-04 | Login success returns token | 200 with bearer access_token | As expected | PASS | tests/test_auth.py |
| AUTH-05 | Login wrong password returns 401 | 401 | As expected | PASS | tests/test_auth.py |
| AUTH-06 | Login unknown user returns 401 | 401 | As expected | PASS | tests/test_auth.py |
| AUTH-07 | Me requires token | 401 without token | As expected | PASS | tests/test_auth.py |
| AUTH-08 | Me with invalid token returns 401 | 401 for forged token | As expected | PASS | tests/test_auth.py |
| AUTH-09 | Me returns logged in user | 200 with own email | As expected | PASS | tests/test_auth.py |
| CARS-01 | Health check | {"status": "ok"} | As expected | PASS | tests/test_cars.py |
| CARS-02 | List cars is public | 200 without login, 1 car listed | As expected | PASS | tests/test_cars.py |
| CARS-03 | List cars filters by category | compact=1 result, luxury=0 results | As expected | PASS | tests/test_cars.py |
| CARS-04 | Get car not found | 404 | As expected | PASS | tests/test_cars.py |
| CARS-05 | Admin can create car | 201, plate upper-cased, active | As expected | PASS | tests/test_cars.py |
| CARS-06 | Customer cannot create car | 403 | As expected | PASS | tests/test_cars.py |
| CARS-07 | Anonymous cannot create car | 401 | As expected | PASS | tests/test_cars.py |
| CARS-08 | Create car with invalid price returns 422 | 422 | As expected | PASS | tests/test_cars.py |
| CARS-09 | Create car duplicate plate returns 409 | first 201, second 409 | As expected | PASS | tests/test_cars.py |
| CARS-10 | Admin can update car price | 200, new price, other fields unchanged | As expected | PASS | tests/test_cars.py |
| CARS-11 | Inactive car is hidden from list | empty list | As expected | PASS | tests/test_cars.py |
| CARS-12 | Admin can delete car without rentals | 204, then 404 | As expected | PASS | tests/test_cars.py |
| CARS-13 | Cannot delete car with rental history | 409 | As expected | PASS | tests/test_cars.py |
| CARS-14 | Available cars excludes booked car | overlapping search empty, later search finds car | As expected | PASS | tests/test_cars.py |
| CARS-15 | Available cars rejects bad dates | 422 | As expected | PASS | tests/test_cars.py |
| DB-01 | Alembic migrations create all tables | users, cars, rentals, alembic_version exist | As expected | PASS | tests/test_database.py |
| DB-02 | Foreign key is enforced | IntegrityError | As expected | PASS | tests/test_database.py |
| DB-03 | Check constraint rejects negative price | IntegrityError | As expected | PASS | tests/test_database.py |
| DB-04 | Unique email constraint | IntegrityError | As expected | PASS | tests/test_database.py |
| UNIT-01 | Rental days counts nights | 3 days | As expected | PASS | tests/test_rental_rules.py |
| UNIT-02 | Rental days minimum one day | 1 day | As expected | PASS | tests/test_rental_rules.py |
| UNIT-03 | Rental days rejects same or earlier end date | ValueError | As expected | PASS | tests/test_rental_rules.py |
| UNIT-04 | Total price is days times daily price | 450.00 | As expected | PASS | tests/test_rental_rules.py |
| UNIT-05 | Total price keeps two decimal places | 299.97 | As expected | PASS | tests/test_rental_rules.py |
| UNIT-06 | Date ranges overlap - partial overlap | True | As expected | PASS | tests/test_rental_rules.py |
| UNIT-07 | Date ranges overlap - one range inside another | True | As expected | PASS | tests/test_rental_rules.py |
| UNIT-08 | Date ranges overlap - back-to-back (no overlap) | False | As expected | PASS | tests/test_rental_rules.py |
| UNIT-09 | Date ranges overlap - separate ranges | False | As expected | PASS | tests/test_rental_rules.py |
| UNIT-10 | Password hash is not plain text and verifies | hash differs; correct=True, wrong=False | As expected | PASS | tests/test_rental_rules.py |
| UNIT-11 | Access token is created | string with 3 JWT parts | As expected | PASS | tests/test_rental_rules.py |
| RENT-01 | Customer can book car and price is calculated | 201, booked, total 450.00 | As expected | PASS | tests/test_rentals.py |
| RENT-02 | Booking requires login | 401 | As expected | PASS | tests/test_rentals.py |
| RENT-03 | Booking in the past is rejected | 422 | As expected | PASS | tests/test_rentals.py |
| RENT-04 | Booking with end before start is rejected | 422 | As expected | PASS | tests/test_rentals.py |
| RENT-05 | Booking unknown car returns 404 | 404 | As expected | PASS | tests/test_rentals.py |
| RENT-06 | Double booking is rejected | second booking 409 | As expected | PASS | tests/test_rentals.py |
| RENT-07 | Back to back booking is allowed | both 201 | As expected | PASS | tests/test_rentals.py |
| RENT-08 | Inactive car cannot be booked | 409 | As expected | PASS | tests/test_rentals.py |
| RENT-09 | My rentals shows only own rentals | only 1 (own) rental | As expected | PASS | tests/test_rentals.py |
| RENT-10 | Customer cannot see other customers rental | 404 | As expected | PASS | tests/test_rentals.py |
| RENT-11 | Customer can cancel own rental and car becomes free | 200 cancelled; same dates bookable (201) | As expected | PASS | tests/test_rentals.py |
| RENT-12 | Cannot cancel twice | second cancel 409 | As expected | PASS | tests/test_rentals.py |
| RENT-13 | Only admin can list all rentals | customer 403, admin 200 | As expected | PASS | tests/test_rentals.py |
| RENT-14 | Admin can complete rental | customer 403, admin 200 completed | As expected | PASS | tests/test_rentals.py |

## 4. Coverage of requirements

| Requirement / story | Tests |
|---|---|
| Register (CAR-3) | AUTH-01 … AUTH-03 |
| Login / JWT (CAR-4, CAR-5) | AUTH-04 … AUTH-09, UNIT-10, UNIT-11 |
| Browse, filter, details (CAR-6 … CAR-8) | CARS-02 … CARS-04, CARS-11 |
| Availability search (CAR-9) | CARS-14, CARS-15 |
| Fleet management, admin only (CAR-10 … CAR-12) | CARS-05 … CARS-13 |
| Booking (CAR-13) | RENT-01 … RENT-05, RENT-08 |
| Price calculation (CAR-14) | UNIT-01 … UNIT-05, RENT-01 |
| Double booking prevention (CAR-15) | UNIT-06 … UNIT-09, RENT-06, RENT-07 |
| My rentals / privacy (CAR-16) | RENT-09, RENT-10 |
| Cancel (CAR-17) | RENT-11, RENT-12 |
| Admin rentals (CAR-18, CAR-19) | RENT-13, RENT-14 |
| Database & migrations (CAR-2) | DB-01 … DB-04 |
| Swagger (CAR-20) | checked manually: `/docs` loads and lists 12 paths |

## 5. Manual smoke test (performed on 7 December 2026)

With the server running (`uvicorn app.main:app`) and seed data loaded:

| Step | Result |
|---|---|
| `GET /` (web page) | 200 |
| `GET /docs` (Swagger UI) | 200 |
| `GET /openapi.json` | 12 paths listed |
| Log in as `customer@carrental.com` | token received |
| `GET /cars/available` for a 3-day period | 12 cars |
| `POST /rentals` for VW Golf (170 PLN/day, 3 days) | 201, total_price 510.00 |
| Same booking again | 409 "Car is already booked for these dates" |
