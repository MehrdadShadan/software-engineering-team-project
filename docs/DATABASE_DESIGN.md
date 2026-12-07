# Database Design

- **Database:** SQLite (file `car_rental.db` in the project folder, not committed to Git)
- **Access:** SQLAlchemy 2 ORM (`app/models.py`, `app/database.py`)
- **Migrations:** Alembic (`alembic/versions/`)
- **Demo data:** `python -m app.seed`

## 1. Entity Relationship Diagram

![ERD](diagrams/rendered/erd.png)

Source: [`diagrams/src/erd.puml`](diagrams/src/erd.puml) · SVG: [`diagrams/rendered/erd.svg`](diagrams/rendered/erd.svg)

## 2. Tables

### `users`
| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | INTEGER | **PK** | auto-increment |
| email | VARCHAR(255) | NOT NULL, **UNIQUE**, indexed | stored in lower case |
| full_name | VARCHAR(100) | NOT NULL | |
| hashed_password | VARCHAR(255) | NOT NULL | bcrypt hash, never the plain password |
| role | VARCHAR(20) | NOT NULL, CHECK in (`customer`, `admin`) | public registration always creates `customer` |
| created_at | DATETIME | NOT NULL, default CURRENT_TIMESTAMP | |

### `cars`
| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | INTEGER | **PK** | |
| brand | VARCHAR(50) | NOT NULL | e.g. Toyota |
| model | VARCHAR(50) | NOT NULL | e.g. Corolla |
| year | INTEGER | NOT NULL | validated 1990-2030 by the API |
| license_plate | VARCHAR(20) | NOT NULL, **UNIQUE** | stored in upper case |
| category | VARCHAR(20) | NOT NULL, CHECK in (`economy`, `compact`, `suv`, `van`, `luxury`) | |
| transmission | VARCHAR(20) | NOT NULL, CHECK in (`manual`, `automatic`) | |
| seats | INTEGER | NOT NULL, CHECK 1-9 | |
| daily_price | NUMERIC(10,2) | NOT NULL, CHECK > 0 | PLN; NUMERIC (not FLOAT) to avoid rounding errors with money |
| is_active | BOOLEAN | NOT NULL | false = out of service, cannot be booked |

### `rentals`
| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | INTEGER | **PK** | |
| user_id | INTEGER | NOT NULL, **FK → users.id**, indexed | who booked |
| car_id | INTEGER | NOT NULL, **FK → cars.id**, indexed | which car |
| start_date | DATE | NOT NULL | pick-up day |
| end_date | DATE | NOT NULL, CHECK end_date > start_date | return day (not charged) |
| total_price | NUMERIC(10,2) | NOT NULL, CHECK >= 0 | calculated by the server, never sent by the client |
| status | VARCHAR(20) | NOT NULL, CHECK in (`booked`, `completed`, `cancelled`) | |
| created_at | DATETIME | NOT NULL, default CURRENT_TIMESTAMP | |

## 3. Relationships and cardinality

| Relationship | Cardinality | Implemented by |
|---|---|---|
| A user makes rentals | **1 user : 0..* rentals** | `rentals.user_id` FK → `users.id` |
| A car is rented in rentals | **1 car : 0..* rentals** | `rentals.car_id` FK → `cars.id` |

`users` and `cars` have a **many-to-many** relationship through `rentals`. `rentals` is an associative
entity with its own attributes (dates, price, status).

## 4. Design decisions

1. **Three tables only.** That is all the Sprint 1 features need. Payments and reviews will get their own tables when those stories are developed.
2. **One `users` table with a `role` column** instead of separate `customers` and `admins` tables (single-table inheritance). Customers and admins have the same attributes, so separate tables would only duplicate columns.
3. **Rule enforcement on two levels.** The API validates input (Pydantic) and gives friendly error messages; the database CHECK, UNIQUE and FOREIGN KEY constraints are the last line of defence if something bypasses the API.
4. **Foreign keys in SQLite** are off by default, so we switch them on for every connection (`PRAGMA foreign_keys=ON` in `app/database.py`). A test checks this (`test_foreign_key_is_enforced`).
5. **Cars with history are deactivated, not deleted.** Deleting a car would break the history of its rentals.
6. **Double booking is checked in the application** (`app/rental_rules.py: is_car_available`): a car is available if no rental with status `booked` overlaps the period. In SQL this is `start_date < :end AND end_date > :start`. Cancelled and completed rentals do not block the car.

## 5. Migrations (Alembic)

| Command | What it does |
|---|---|
| `alembic upgrade head` | Creates or updates the database to the newest version |
| `alembic downgrade -1` | Undoes the last migration |
| `alembic history` | Lists all migrations |
| `alembic current` | Shows the version the database is on |
| `alembic revision --autogenerate -m "message"` | Creates a new migration after changing `app/models.py` |

Current migration: `d6d101bfa600_create_users_cars_rentals_tables.py`. It creates all three tables,
their constraints and indexes.

## 6. Seed data (`python -m app.seed`)

| Type | Data |
|---|---|
| Admin | `admin@carrental.com` / `Admin123!` |
| Customer | `customer@carrental.com` / `Customer123!` |
| Cars | 8 cars: Toyota Yaris, Skoda Fabia, VW Golf, Toyota Corolla, Kia Sportage, Dacia Duster, Ford Transit Custom, BMW 5 Series (110-450 PLN/day) |

These passwords are for local demos only.

## 7. How to look at the database during the demo

Option A - from Python (no extra tools):
```bash
python -c "import sqlite3; c=sqlite3.connect('car_rental.db'); [print(r) for r in c.execute('SELECT id, brand, model, daily_price, is_active FROM cars')]"
python -c "import sqlite3; c=sqlite3.connect('car_rental.db'); [print(r) for r in c.execute('SELECT id, user_id, car_id, start_date, end_date, total_price, status FROM rentals')]"
```

Option B - a GUI: open `car_rental.db` in **DB Browser for SQLite** (free) or in the VS Code extension
"SQLite Viewer". There you can show the tables, the data and the schema (Database Structure tab).
