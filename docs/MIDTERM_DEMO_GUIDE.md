# Mid-Term Demo Guide

**Monday 7 December 2026, 13:15, room AHEB303** · dr inż. Jarosław Wojciechowski
**Team:** Ali Deniz Sen (168629) · Mehrdad Shadan (168755)
**Planned length:** about 15 minutes of demo plus questions

The lecturer wants to see **real tools**, not slides. Everything below is live.

---

## 1. Before the presentation (do this 20 minutes before)

### 1.1 Start the application
```powershell
cd software-engineering-team-project
.venv\Scripts\activate            # Windows (macOS/Linux: source .venv/bin/activate)
alembic upgrade head               # make sure the database is up to date
python -m app.seed                 # demo users + cars (safe to run again)
uvicorn app.main:app --reload
```
Check that http://localhost:8000/docs opens.

> **Fresh database before the demo (optional):** stop the server, delete `car_rental.db`, then run
> `alembic upgrade head` and `python -m app.seed` again. This also shows the lecturer that the migrations work.

### 1.2 Open these tabs (in this order)
1. **GitHub Project board** - https://github.com/users/MehrdadShadan/projects/1 (Board view) and the Issues list
2. **GitHub** - the repository home page (README with the CI badge)
3. **GitHub** - the Actions tab (latest green run on `main`)
4. **GitHub** - Pull requests → Closed
5. **Swagger UI** - http://localhost:8000/docs
6. **Web page** - http://localhost:8000/
7. **VS Code** - the project open, with a terminal ready in the project folder (venv activated)
8. **docs/diagrams/rendered/** - the PNGs (or the docs on GitHub, which show the images)

### 1.3 Demo accounts
| Role | Email | Password |
|---|---|---|
| Admin | `admin@carrental.com` | `Admin123!` |
| Customer | `customer@carrental.com` | `Customer123!` |

### 1.4 Backup plan
- If the Wi-Fi fails: the app runs fully offline (SQLite + localhost). Show the docs and diagrams from the local folder.
- If port 8000 is busy: `uvicorn app.main:app --port 8001` (then use `:8001` in the URLs).

---

## 2. Demonstration order and speaking script

The script is a guide - say it in your own words. Each of you explains **your own area**.

### Part 1 - Introduction (Mehrdad, ~1 min)
> "Good afternoon. We are Mehrdad Shadan and Ali Deniz Sen, and our project is a car rental system.
> Customers can register, search for cars that are free on their dates, and book them. The system
> calculates the price and makes sure a car can't be booked twice. Administrators manage the fleet and the
> rentals. Technically it is a REST API in Python with FastAPI, connected to a relational SQLite database.
> In this sprint I was the Scrum Master and I owned authentication, the rental logic and the GitHub
> repository. Ali was Product Owner and QA/DevOps lead, and owned the database, the car catalogue,
> testing and CI."

### Part 2 - Scrum board and Agile (Ali as Product Owner, ~3 min)
**Show:** GitHub Project board → columns → open one issue (CAR-15) → Story Points / Priority / Sprint fields → milestone Sprint 1.
> "The course suggests Jira, but Jira asked us for a bank card, which we don't have. So we used GitHub
> Projects. It has the same Scrum features and it links every story to our code."
> "Our Product Backlog has 32 user stories. Each story uses the 'As a…, I want…, so that…' format and has
> BDD acceptance criteria. For example CAR-15, *Prevent double booking*: Given car A is booked from day 1
> to 5, when someone books it from day 3 to 7, then the system rejects it with 409.
> We estimate in Fibonacci story points. Sprint 1 had 22 stories and 75 points. Our board has the
> required workflow: To Do, In Progress, Code Review/PR, QA/Testing, Done.
> Our Definition of Done says a story is done only when it is merged through a PR, the CI is green, and
> it has tests."

**Then show** `docs/SPRINT_1_REPORT.md` (progress, review, retro) and say honestly:
> "We don't have a real daily burndown for Sprint 1, because we created the board late. Our
> report says this openly, and our retrospective action is to use the board daily from Sprint 2."

### Part 3 - Roles (Mehrdad as Scrum Master, ~30 s)
**Show:** `docs/TEAM_RESPONSIBILITIES.md`.
> "Because we are only two, we combined roles: I am Scrum Master, Ali is Product Owner and QA/DevOps
> lead. The matrix shows who leads each area. In Sprint 2 we plan to rotate the roles."

### Part 4 - UML and design (Ali: use case + ERD, Mehrdad: class + sequence, ~3 min)
**Ali shows** `use_case_diagram.png`:
> "We have three actors. Customer and Administrator inherit from Visitor, so they can do everything a
> visitor can. *Include* means a step that always happens: booking always includes checking
> availability, calculating the price and authenticating. *Extend* means optional behaviour: filtering
> extends browsing, and cancelling extends viewing my rentals."

**Ali shows** `docs/USE_CASE_SPECIFICATIONS.md` → UC-05 Book a car (main flow + exceptions E1-E5), then `erd.png`:
> "There are three tables. A rental connects one user with one car for a date range, so users and cars
> have a many-to-many relationship through rentals. We have primary keys, foreign keys, unique email and
> license plate, and CHECK constraints, for example that the price is positive and the end date is after
> the start date."

**Mehrdad shows** `domain_class_diagram.png` and `sequence_book_car.png`:
> "In the domain model Customer and Administrator are subclasses of User. In the database we store them
> in one table with a role column. The sequence diagram shows what happens when you book: token check,
> date validation, availability check, price calculation, insert."

### Part 5 - Backend, database and Swagger (Mehrdad: auth + rentals, Ali: cars + DB, ~5 min)
**Mehrdad, in Swagger UI:**
1. `POST /auth/register` → *Try it out* → register a new user → **201**. Point out: no password in the response.
2. Same email again → **409**.
3. Click **Authorize** → username `customer@carrental.com`, password `Customer123!` → *Authorize*.
4. `GET /auth/me` → **200** with the profile. Then *Logout* in Authorize → `GET /auth/me` → **401**. Log in again.
   > "The password is hashed with bcrypt. After login we get a JWT that expires in 60 minutes. Swagger
   > sends it in the Authorization header."

**Ali, in Swagger UI:**
5. `GET /cars?category=suv` → filtered list.
6. `GET /cars/available` with two dates → free cars.
7. `POST /cars` **as the customer** → **403 Forbidden** ("only admins can manage the fleet").

**Mehrdad:**
8. `POST /rentals` → `{"car_id": 3, "start_date": "<tomorrow>", "end_date": "<in 4 days>"}` → **201**, `total_price` = 3 × 170 = **510.00**.
9. Execute the same request again → **409 "Car is already booked for these dates"**.
10. `GET /rentals/me` → the booking. `PATCH /rentals/{id}/cancel` → status `cancelled`.

**Ali - the database is real:**
11. In the terminal:
    ```powershell
    python -c "import sqlite3; c=sqlite3.connect('car_rental.db'); [print(r) for r in c.execute('SELECT id, user_id, car_id, start_date, end_date, total_price, status FROM rentals')]"
    alembic current
    alembic history
    ```
    > "Here is the rental we just created via the API. The schema is created by Alembic migrations;
    > `alembic current` shows the database is at the latest version."
12. Optional: open `car_rental.db` in DB Browser for SQLite → Database Structure.
13. Show http://localhost:8000/openapi.json briefly: "This is the OpenAPI specification Swagger is generated from."

**Optional (30 s):** the web page http://localhost:8000/ → log in as customer → Search → Book.

### Part 6 - GitHub, traceability and CI/CD (Mehrdad: Git, Ali: CI + tests, ~3 min)
**Mehrdad, on GitHub:**
- Branches: `feature/CAR-1-project-setup` … `docs/CAR-23-uml-and-agile-docs`.
- Closed Pull Requests: every PR title starts with the issue key.
- Terminal:
  ```powershell
  git log --oneline --graph --all
  git log --oneline --grep "CAR-15"
  ```
  > "Traceability works like this: Jira issue CAR-15 → branch feature/CAR-13-rental-booking → commit
  > 'CAR-14 CAR-15 Add price calculation and availability rules' → pull request → merged into main →
  > the feature I just showed in Swagger."

**Ali, on GitHub Actions:**
- Actions tab → latest run on `main` → open the job → steps: install, Ruff lint, Alembic migration, pytest.
  > "On every push GitHub Actions installs the dependencies, runs Ruff, applies the migrations to a fresh
  > database and runs all tests. If anything fails, the run is red and we don't merge."
- Terminal: `pytest` → **53 passed**. Optionally `pytest -k double_booking -v`.
  > "We have unit tests for the price and overlap rules, API tests for every endpoint including failure
  > cases, and database tests that check the migrations and the constraints. Each test uses its own
  > in-memory database."

### Part 7 - Closing (Ali, ~30 s)
> "To sum up: we have a working REST API connected to a relational database, authentication with JWT,
> 53 automated tests, a CI pipeline, UML documentation and a Scrum backlog on GitHub Projects. Next sprint we plan to add
> changing booking dates, email confirmations and deployment with PostgreSQL. Thank you, we're happy to
> answer questions."

---

## 3. Likely questions and honest answers

| Question | Simple, correct answer |
|---|---|
| Why FastAPI? | It's simple, it validates input automatically with Pydantic, and it generates Swagger documentation from our code. |
| Why SQLite and not PostgreSQL/MySQL? | SQLite is a full relational database with SQL, keys and constraints, but it is a single file with no server. That makes setup and the demo reliable. We use SQLAlchemy, so moving to PostgreSQL means changing `DATABASE_URL`; that's backlog item CAR-30. |
| What is an ORM? | It maps Python classes to database tables. We write `models.Car` and SQLAlchemy generates the SQL. |
| What is a migration? Why Alembic? | A versioned script that changes the database schema. Everyone (and the CI) gets exactly the same schema with `alembic upgrade head`, and changes can be undone with `downgrade`. |
| How are passwords stored? | Only a bcrypt hash with a random salt is stored. bcrypt is deliberately slow, which makes brute force hard. We never store or return the plain password. |
| What is a JWT? What's inside? | A signed token: header, payload, signature. Our payload has the user id (`sub`) and the expiry (`exp`). The server checks the signature with its secret key, so the client can't change it. It expires after 60 minutes. |
| What's the difference between 401 and 403? | 401 = we don't know who you are (no or invalid token). 403 = we know who you are, but you're not allowed (e.g. a customer calling an admin endpoint). |
| How do you prevent double booking? | Before saving, we look for a `booked` rental of the same car where `start < new_end AND end > new_start`. If one exists, we return 409. Back-to-back bookings are allowed, because the return day is free. |
| How is the price calculated? Why not a float? | Days × daily price, with the return day not counted. Money uses `Decimal` / `NUMERIC(10,2)`, because floats have rounding errors. |
| Why can't the client send the price? | Then a customer could change it. The server always calculates it. |
| Difference between include and extend? | Include: always executed as part of the base use case (booking always checks availability). Extend: optional, only in some cases (filtering while browsing). |
| Why don't you delete cars with rentals? | We would lose the rental history, and the foreign keys would break. We deactivate them instead (`is_active = false`). |
| How do tests avoid touching the real database? | `conftest.py` creates an in-memory SQLite database for each test and overrides FastAPI's `get_db` dependency. |
| What does the CI do? | GitHub Actions on every push: install, Ruff lint and format check, Alembic migration, pytest. |
| What is your Definition of Done? | Merged by PR, CI green, acceptance criteria met, tests written, migration if the DB changed, visible in Swagger, Jira issue in Done. |
| How did you estimate? | Fibonacci story points, relative to a small reference story (CAR-5 = 1 point). Booking is the most complex (8). |
| Why is the board history / burndown so short? / Why not Jira? | Honest answer: we created the board late, so there is no daily history for Sprint 1. Our report says so, and our retrospective action is to use the board daily from Sprint 2. |
| Is this microservices? | No. It is one application with layers (routers, schemas, business rules, models). That's appropriate for a small system and a small team. |
| What would you do next? | Change booking dates, payment, email confirmation, PostgreSQL and deployment (backlog CAR-24 … CAR-32). |

## 4. Checklist 10 minutes before
- [ ] Server running, `/docs` opens, logged-in state cleared in Swagger
- [ ] Database seeded (12 cars, 2 demo users)
- [ ] GitHub Project board open, Sprint 1 visible
- [ ] GitHub Actions: latest run on `main` is green
- [ ] Terminal open in the project folder with venv activated
- [ ] Laptop charger, HDMI adapter
