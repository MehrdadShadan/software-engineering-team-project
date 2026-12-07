# Project Overview - Car Rental System

**Course:** Software Engineering - Team Engineering Project
**University:** AHE University, Łódź · Group D1, Computer Science, Semester 5 (full-time)
**Team:** Ali Deniz Sen (168629), Mehrdad Shadan (168755)
**Lecturer:** dr inż. Jarosław Wojciechowski
**Repository:** https://github.com/MehrdadShadan/software-engineering-team-project

## 1. The idea

A small car rental company wants to stop taking bookings by phone and in a spreadsheet. We are building
a **web-based car rental system** where:

- **visitors** can browse the fleet and check which cars are free for their dates,
- **customers** can register, log in, book a car and cancel their bookings,
- **administrators** can manage the fleet (add, edit, deactivate, delete cars) and manage rentals
  (see all rentals, mark a car as returned).

## 2. Objectives

1. Deliver a working **REST API** connected to a **relational database** (mandatory requirement).
2. Make double bookings impossible and calculate prices automatically on the server.
3. Secure the system with **registration, login, hashed passwords and JWT tokens**.
4. Provide live API documentation (**Swagger UI**) and a simple web page for customers.
5. Work in an **Agile (Scrum)** way with a Jira backlog, sprints and a Git workflow linked to Jira issues.
6. Keep quality under control with **automated tests** and a **CI pipeline** (GitHub Actions).

## 3. Scope

### In scope for the MVP (Sprint 0 + Sprint 1)
- User registration, login (JWT), "my profile"
- Car catalogue with filters and availability search by dates
- Fleet management for administrators
- Booking with automatic price calculation and double-booking prevention
- My rentals, cancellation, admin overview, completing a rental
- Swagger UI, simple HTML web page, automated tests, CI pipeline
- UML diagrams and design documentation

### Out of scope for now (future sprints, see the Product Backlog)
Online payments, email notifications, reviews, reports, car photos, password reset, changing booking
dates, blocking users, PostgreSQL and cloud deployment.

## 4. Initial requirements

### Functional requirements
| ID | Requirement | Stories |
|---|---|---|
| FR-1 | A visitor can register with email, full name and password. | CAR-3 |
| FR-2 | A registered user can log in and receive an access token. | CAR-4, CAR-5 |
| FR-3 | Anyone can see the list of active cars and filter it. | CAR-6, CAR-7, CAR-8 |
| FR-4 | Anyone can search which cars are free for a date range. | CAR-9 |
| FR-5 | A logged-in customer can book a free car for a date range. | CAR-13 |
| FR-6 | The system calculates the total price (days × daily price). | CAR-14 |
| FR-7 | The system rejects overlapping bookings for the same car. | CAR-15 |
| FR-8 | A customer can see and cancel their own bookings. | CAR-16, CAR-17 |
| FR-9 | An administrator can add, edit, deactivate and delete cars. | CAR-10, CAR-11, CAR-12 |
| FR-10 | An administrator can see all rentals and mark a rental as completed. | CAR-18, CAR-19 |

### Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-1 | Passwords are never stored in plain text (bcrypt hashing). |
| NFR-2 | Protected endpoints require a valid JWT; admin endpoints require the admin role. |
| NFR-3 | All input is validated; errors return clear HTTP status codes (401, 403, 404, 409, 422). |
| NFR-4 | The database schema is created and changed only through versioned migrations (Alembic). |
| NFR-5 | Every push is checked automatically by linting and tests (GitHub Actions). |
| NFR-6 | The API is documented automatically (OpenAPI / Swagger UI). |
| NFR-7 | The project can be set up on a new computer in a few minutes using the README. |

## 5. Technology selection

| Area | Choice | Why we chose it |
|---|---|---|
| Language | Python 3.12 | We both know Python best; readable for beginners. |
| Web framework | FastAPI | Simple, fast, validates input with Pydantic and generates Swagger UI automatically. |
| Database | SQLite | A real relational database (PK, FK, constraints) that needs no server installation, so the demo works on any laptop. |
| ORM | SQLAlchemy 2 | Standard Python ORM; lets us switch to PostgreSQL later by changing one setting (`DATABASE_URL`). |
| Migrations | Alembic | Official migration tool for SQLAlchemy. |
| Validation | Pydantic 2 | Built into FastAPI. |
| Authentication | JWT (PyJWT) + bcrypt | Industry-standard, stateless, easy to test in Swagger. |
| Testing | Pytest + FastAPI TestClient | Simple syntax, the standard in Python. |
| Linting | Ruff | One fast tool for code style and common bugs. |
| CI | GitHub Actions | Built into GitHub, free for public repositories. |
| Agile tool | GitHub Projects (Scrum board) + GitHub Issues | The course suggests Jira, but Jira required a bank card. GitHub Projects is free, has the same workflow features and links stories to code. |
| Diagrams | PlantUML | Diagrams are text files, so they are versioned in Git like code. |

## 6. Where to find what

| Topic | Document |
|---|---|
| Agile process, Sprint 0, Definition of Done | [AGILE_METHODOLOGY.md](AGILE_METHODOLOGY.md) |
| Product Backlog (32 user stories) | [PRODUCT_BACKLOG.md](PRODUCT_BACKLOG.md) |
| Roles and responsibilities | [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md) |
| Use case diagram and specifications | [USE_CASE_SPECIFICATIONS.md](USE_CASE_SPECIFICATIONS.md) |
| Database design and ERD | [DATABASE_DESIGN.md](DATABASE_DESIGN.md) |
| Architecture, class and sequence diagrams | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Tests and results | [TESTING.md](TESTING.md) |
| Git workflow and CI/CD | [DEVOPS.md](DEVOPS.md) |
| Sprint 1 report | [SPRINT_1_REPORT.md](SPRINT_1_REPORT.md) |
| Presentation guide | [MIDTERM_DEMO_GUIDE.md](MIDTERM_DEMO_GUIDE.md) |
| Scrum board | https://github.com/users/MehrdadShadan/projects/1 |
| Jira-ready export | [jira/JIRA_SETUP.md](jira/JIRA_SETUP.md) |
