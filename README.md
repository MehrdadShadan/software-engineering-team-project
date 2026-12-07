# Car Rental System

[![CI](https://github.com/MehrdadShadan/software-engineering-team-project/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/MehrdadShadan/software-engineering-team-project/actions/workflows/ci.yml)

A REST API (plus a simple web page) for a car rental company. Customers register, search for cars that are
free on their dates and book them; the system calculates the price and prevents double bookings.
Administrators manage the fleet and the rentals.

**Team project - Software Engineering, AHE University Łódź, group D1 (CS, semester 5)**
Ali Deniz Sen (168629) · Mehrdad Shadan (168755) · Issue key: `CAR`

**Scrum board:** [GitHub Project - Car Rental System Scrum Board](https://github.com/users/MehrdadShadan/projects/1) · **Backlog:** [GitHub Issues CAR-1 … CAR-32](https://github.com/MehrdadShadan/software-engineering-team-project/issues)

| | |
|---|---|
| Backend | Python 3.12 · FastAPI · Pydantic |
| Database | SQLite (relational) · SQLAlchemy 2 ORM · Alembic migrations |
| Security | bcrypt password hashing · JWT bearer tokens |
| Quality | Pytest (53 tests) · Ruff · GitHub Actions CI |
| Docs | Swagger UI at `/docs` · PlantUML diagrams in `docs/diagrams` |

## Quick start

Requirements: **Python 3.11+** and Git.

```bash
git clone https://github.com/MehrdadShadan/software-engineering-team-project.git
cd software-engineering-team-project

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
alembic upgrade head        # create the database tables (car_rental.db)
python -m app.seed          # demo admin, customer and 12 cars
uvicorn app.main:app --reload
```

Then open:

| URL | What |
|---|---|
| http://localhost:8000/docs | **Swagger UI**: try every endpoint |
| http://localhost:8000/ | Simple web page (log in, search, book, cancel) |
| http://localhost:8000/openapi.json | OpenAPI specification |
| http://localhost:8000/health | Health check |

**Demo accounts** (local only): admin `admin@carrental.com` / `Admin123!`,
customer `customer@carrental.com` / `Customer123!`

**Testing protected endpoints in Swagger:** click **Authorize**, enter the email as *username* and the password.

## Run the tests and the linter

```bash
pytest                  # 53 tests
ruff check .            # lint
ruff format --check .   # formatting
```

## API overview

| Method | Endpoint | Access |
|---|---|---|
| POST | `/auth/register` | public |
| POST | `/auth/login` | public |
| GET | `/auth/me` | logged in |
| GET | `/cars`, `/cars/{id}`, `/cars/available` | public |
| POST / PUT / DELETE | `/cars`, `/cars/{id}` | admin |
| POST | `/rentals` | logged in |
| GET | `/rentals/me`, `/rentals/{id}` | owner (or admin) |
| PATCH | `/rentals/{id}/cancel` | owner or admin |
| GET | `/rentals` | admin |
| PATCH | `/rentals/{id}/complete` | admin |

Full table with status codes: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md#3-rest-api)

## API usage examples

Start the server with `uvicorn app.main:app --reload`, then use the examples below with `curl`. Replace the example dates and IDs with values that are valid for your local database.

### Register a customer

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"new.customer@example.com","full_name":"New Customer","password":"Customer123!"}'
```

### Log in and save the access token

The login endpoint uses OAuth2 form fields. The `username` field contains the email address.

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=customer@carrental.com&password=Customer123!"

# Save a returned token for requests below (replace the value with the real token).
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Get the current user

```bash
curl http://localhost:8000/auth/me \
  -H "Authorization: Bearer $TOKEN"
```

### Search active cars

```bash
# Filter the fleet by category, transmission, maximum daily price and minimum seats.
curl "http://localhost:8000/cars?category=compact&transmission=automatic&max_price=200&min_seats=4"

# Find cars available for a date range.
curl "http://localhost:8000/cars/available?start_date=2026-12-20&end_date=2026-12-25"
```

The `/cars/available` range uses `start_date` as the pick-up date and `end_date` as the return date. The end date must be after the start date.

### Create a rental

This endpoint requires authentication. The server calculates `total_price` and rejects unavailable or conflicting dates.

```bash
curl -X POST http://localhost:8000/rentals \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"car_id":1,"start_date":"2026-12-20","end_date":"2026-12-25"}'
```

### View, cancel or complete a rental

```bash
# List rentals belonging to the logged-in customer.
curl http://localhost:8000/rentals/me \
  -H "Authorization: Bearer $TOKEN"

# Cancel rental 1 (owner or admin).
curl -X PATCH http://localhost:8000/rentals/1/cancel \
  -H "Authorization: Bearer $TOKEN"

# Complete rental 1 (admin only).
curl -X PATCH http://localhost:8000/rentals/1/complete \
  -H "Authorization: Bearer $TOKEN"
```

### Add a car (admin only)

Log in with `admin@carrental.com` / `Admin123!` to obtain an admin token, then:

```bash
curl -X POST http://localhost:8000/cars \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"brand":"Toyota","model":"Corolla","year":2024,"license_plate":"EL 12345","category":"compact","transmission":"automatic","seats":5,"daily_price":150.00,"is_active":true}'
```

The interactive Swagger UI at http://localhost:8000/docs provides the same endpoints with request and response schemas.

## Project structure

```
app/                 FastAPI application
  main.py            app entry point
  models.py          database tables (User, Car, Rental)
  schemas.py         request/response validation
  security.py        bcrypt + JWT + permission checks
  rental_rules.py    price calculation and availability rules
  routers/           auth.py, cars.py, rentals.py
  static/            web page
alembic/             database migrations
tests/               automated tests
docs/                documentation and UML diagrams
.github/workflows/   CI pipeline
```

## Documentation

| Document | Content |
|---|---|
| [PROJECT_OVERVIEW](docs/PROJECT_OVERVIEW.md) | Idea, objectives, requirements, technology choice |
| [AGILE_METHODOLOGY](docs/AGILE_METHODOLOGY.md) | Scrum process, board workflow, Definition of Done, **Sprint 0** |
| [PRODUCT_BACKLOG](docs/PRODUCT_BACKLOG.md) | 32 user stories with BDD acceptance criteria and story points |
| [TEAM_RESPONSIBILITIES](docs/TEAM_RESPONSIBILITIES.md) | Scrum roles and responsibility matrix |
| [USE_CASE_SPECIFICATIONS](docs/USE_CASE_SPECIFICATIONS.md) | Use case diagram and 3 full specifications |
| [DATABASE_DESIGN](docs/DATABASE_DESIGN.md) | ERD, tables, constraints, migrations |
| [ARCHITECTURE](docs/ARCHITECTURE.md) | Layers, REST API, security, class and sequence diagrams |
| [TESTING](docs/TESTING.md) | Test strategy and results |
| [DEVOPS](docs/DEVOPS.md) | Git workflow, traceability, CI pipeline |
| [SPRINT_1_REPORT](docs/SPRINT_1_REPORT.md) | Sprint backlog, progress, review, retrospective |
| [MIDTERM_DEMO_GUIDE](docs/MIDTERM_DEMO_GUIDE.md) | Presentation plan, script, Q&A |
| [jira/JIRA_SETUP](docs/jira/JIRA_SETUP.md) | Jira import file and guide (if we move the backlog to Jira later) |

## Workflow

Branch per Jira issue (`feature/CAR-13-rental-booking`) → commits starting with the key
(`CAR-15 Add availability rules`) → Pull Request → CI green → merge into `main`.
Details: [docs/DEVOPS.md](docs/DEVOPS.md).
