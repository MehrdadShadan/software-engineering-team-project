# Architecture

## 1. Overview

The system is a single **FastAPI** application (a simple layered monolith, not microservices) with one
**SQLite** database. It is easy to run, test and explain, and it fits the size of the project.

```
 Browser (web page "/")      Swagger UI ("/docs")      Tests (pytest + TestClient)
            \                        |                        /
             \______________ HTTP + JSON (REST) _____________/
                                     |
                       ┌─────────────▼──────────────┐
                       │  FastAPI app  (app/main.py) │
                       ├─────────────────────────────┤
  Routers / API layer  │ auth.py   cars.py  rentals.py│  ← HTTP methods, status codes, permissions
  Validation           │ schemas.py (Pydantic)       │  ← checks input, shapes output
  Security             │ security.py (bcrypt, JWT)   │  ← who is logged in, is it an admin?
  Business rules       │ rental_rules.py             │  ← price, overlap, availability
  Data access          │ models.py + database.py     │  ← SQLAlchemy ORM, sessions
                       └─────────────┬──────────────┘
                                     │ SQL
                              ┌──────▼──────┐
                              │ SQLite DB   │  ← schema managed by Alembic migrations
                              └─────────────┘
```

## 2. Source code structure

```
app/
├── main.py           creates the FastAPI app, registers routers, /health, serves the web page
├── config.py         settings from environment variables (DATABASE_URL, SECRET_KEY, token lifetime)
├── database.py       SQLAlchemy engine, session, Base class, get_db() dependency
├── models.py         database tables: User, Car, Rental
├── schemas.py        Pydantic models for request/response JSON
├── security.py       password hashing, JWT creation, get_current_user, require_admin
├── rental_rules.py   business rules: rental days, total price, overlap, availability
├── seed.py           demo data
├── routers/
│   ├── auth.py       /auth/register, /auth/login, /auth/me
│   ├── cars.py       /cars ... (browse, search, admin CRUD)
│   └── rentals.py    /rentals ... (book, list, cancel, complete)
└── static/index.html simple web page (HTML + JavaScript fetch calls)
alembic/              migrations
tests/                automated tests
```

## 3. REST API

| Method | Endpoint | Access | Description | Success | Errors |
|---|---|---|---|---|---|
| POST | `/auth/register` | public | Create customer account | 201 | 409, 422 |
| POST | `/auth/login` | public | Get JWT (form: username=email, password) | 200 | 401, 422 |
| GET | `/auth/me` | logged in | Current user profile | 200 | 401 |
| GET | `/cars` | public | List active cars; filters `category`, `transmission`, `max_price`, `min_seats` | 200 | 422 |
| GET | `/cars/available` | public | Cars free for `start_date`-`end_date` | 200 | 422 |
| GET | `/cars/{car_id}` | public | Car details | 200 | 404 |
| POST | `/cars` | admin | Add car | 201 | 401, 403, 409, 422 |
| PUT | `/cars/{car_id}` | admin | Update car (partial) | 200 | 401, 403, 404, 409, 422 |
| DELETE | `/cars/{car_id}` | admin | Delete car without history | 204 | 401, 403, 404, 409 |
| POST | `/rentals` | logged in | Book a car | 201 | 401, 404, 409, 422 |
| GET | `/rentals/me` | logged in | My rentals | 200 | 401 |
| GET | `/rentals` | admin | All rentals; filter `rental_status` | 200 | 401, 403 |
| GET | `/rentals/{rental_id}` | owner or admin | One rental | 200 | 401, 404 |
| PATCH | `/rentals/{rental_id}/cancel` | owner or admin | Cancel booked rental | 200 | 401, 404, 409 |
| PATCH | `/rentals/{rental_id}/complete` | admin | Mark car returned | 200 | 401, 403, 404, 409 |
| GET | `/health` | public | Server check | 200 | - |

Interactive documentation: **http://localhost:8000/docs** (Swagger UI) and **/redoc**. The machine-readable
OpenAPI specification is at **/openapi.json**.

### HTTP status codes we use
| Code | When |
|---|---|
| 200 OK / 201 Created / 204 No Content | success (read/update, create, delete) |
| 401 Unauthorized | no token, invalid or expired token, wrong login |
| 403 Forbidden | logged in, but not an admin |
| 404 Not Found | resource doesn't exist (or belongs to another customer) |
| 409 Conflict | business rule broken: duplicate email/plate, double booking, wrong status |
| 422 Unprocessable Entity | invalid input (validation) |

## 4. Authentication and authorisation

1. **Register:** the password is hashed with **bcrypt** (with a random salt) and only the hash is stored.
2. **Login:** if the password matches, the server creates a **JWT** `{"sub": user_id, "exp": now + 60 min}`
   signed with `SECRET_KEY` (HS256).
3. **Protected requests:** the client sends `Authorization: Bearer <token>`. The `get_current_user`
   dependency checks the signature and expiry and loads the user. `require_admin` additionally checks
   `role == "admin"`.
4. Admins cannot be created through `/auth/register`; the demo admin comes from the seed script.
5. A customer who asks for another customer's rental gets **404**, not 403, so they can't tell
   whether that rental exists.

Note: any logged-in user, including an admin, can book a car. In the domain model booking is a
customer action, but we did not block admins from it in Sprint 1.

## 5. Domain class diagram

![Domain class diagram](diagrams/rendered/domain_class_diagram.png)

Source: [`diagrams/src/domain_class_diagram.puml`](diagrams/src/domain_class_diagram.puml)

The domain model shows **Customer** and **Administrator** as subclasses of an abstract **User**. In the code
and the database they are one `User` class / `users` table with a `role` column (single-table
inheritance). Methods like `Rental.calculateTotalPrice()` or `Car.isAvailable()` are implemented as
functions in `app/rental_rules.py` and in the routers.

## 6. Sequence diagrams

### Log in
![Sequence - log in](diagrams/rendered/sequence_login.png)

### Book a car
![Sequence - book a car](diagrams/rendered/sequence_book_car.png)

Sources: [`sequence_login.puml`](diagrams/src/sequence_login.puml),
[`sequence_book_car.puml`](diagrams/src/sequence_book_car.puml)

## 7. Important technical decisions

| Decision | Reason |
|---|---|
| One application, not microservices | Small team and small domain; microservices would add complexity without benefit. |
| SQLite | Real relational DB with no installation; easy demo; easy switch to PostgreSQL via `DATABASE_URL`. |
| Business rules in a separate module | They can be unit-tested without HTTP or a database. |
| Price calculated on the server | The client can't manipulate the price. |
| Return day not charged | Common rental rule; allows back-to-back bookings on the same day. |
| `NUMERIC(10,2)` and Python `Decimal` for money | Floats cause rounding errors (0.1 + 0.2 ≠ 0.3). |
| OAuth2 password form for login | Makes the Swagger **Authorize** button work out of the box. |

## 8. Updating the diagrams

Diagrams are PlantUML text files in `docs/diagrams/src/`. To re-render them: paste the file into
https://www.plantuml.com/plantuml or use the VS Code "PlantUML" extension, and export PNG/SVG to
`docs/diagrams/rendered/`.
