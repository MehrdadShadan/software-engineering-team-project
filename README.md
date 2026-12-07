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
python -m app.seed          # demo admin, customer and 8 cars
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
