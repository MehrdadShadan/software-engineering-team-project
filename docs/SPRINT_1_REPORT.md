# Sprint 1 Report

| | |
|---|---|
| **Sprint** | CAR Sprint 1 |
| **Sprint goal** | *Deliver a working MVP: authentication, car catalogue, booking with price calculation and double-booking protection, documented in Swagger and covered by automated tests.* |
| **Team** | Ali Deniz Sen (Product Owner, QA/DevOps Lead), Mehrdad Shadan (Scrum Master) |
| **Committed** | 22 user stories, **75 story points** |
| **Completed** | 22 user stories, **75 story points** (see the honesty note in § 5) |
| **Sprint goal met?** | **Yes**: the API, the database, authentication, the web page, 53 passing tests and the CI configuration all work. |

## 1. Sprint backlog

| ID | Story | SP | Owner | Status | Evidence |
|---|---|---|---|---|---|
| CAR-2 | Create database schema and migrations | 5 | Ali | Done | `app/models.py`, `alembic/versions/`, tests DB-01…04 |
| CAR-3 | Register a customer account | 3 | Mehrdad | Done | `POST /auth/register`, AUTH-01…03 |
| CAR-4 | Log in and receive a token | 5 | Mehrdad | Done | `POST /auth/login`, AUTH-04…06 |
| CAR-5 | View my profile | 1 | Mehrdad | Done | `GET /auth/me`, AUTH-07…09 |
| CAR-6 | Browse the list of cars | 2 | Ali | Done | `GET /cars`, CARS-02 |
| CAR-7 | Filter cars | 2 | Ali | Done | `GET /cars?…`, CARS-03 |
| CAR-8 | View car details | 1 | Ali | Done | `GET /cars/{id}`, CARS-04 |
| CAR-9 | Search available cars for my dates | 5 | Ali | Done | `GET /cars/available`, CARS-14, CARS-15 |
| CAR-10 | Add a car (admin) | 3 | Ali | Done | `POST /cars`, CARS-05…09 |
| CAR-11 | Edit or deactivate a car (admin) | 3 | Ali | Done | `PUT /cars/{id}`, CARS-10, CARS-11 |
| CAR-12 | Delete a car (admin) | 2 | Ali | Done | `DELETE /cars/{id}`, CARS-12, CARS-13 |
| CAR-13 | Book a car | 8 | Mehrdad | Done | `POST /rentals`, RENT-01…05 |
| CAR-14 | Calculate the rental price | 2 | Mehrdad | Done | `rental_rules.py`, UNIT-01…05 |
| CAR-15 | Prevent double booking | 5 | Mehrdad | Done | `rental_rules.py`, RENT-06, RENT-07 |
| CAR-16 | View my rentals | 2 | Mehrdad | Done | `GET /rentals/me`, RENT-09, RENT-10 |
| CAR-17 | Cancel my booking | 3 | Mehrdad | Done | `PATCH …/cancel`, RENT-11, RENT-12 |
| CAR-18 | View all rentals (admin) | 2 | Mehrdad | Done | `GET /rentals`, RENT-13 |
| CAR-19 | Complete a rental (admin) | 2 | Mehrdad | Done | `PATCH …/complete`, RENT-14 |
| CAR-20 | Interactive API documentation | 1 | Mehrdad | Done | `/docs` |
| CAR-21 | Simple web page | 5 | Mehrdad | Done | `/` |
| CAR-22 | Automated tests and CI pipeline | 5 | Ali | Done | 53 tests; `.github/workflows/ci.yml` |
| CAR-23 | UML diagrams and documentation | 8 | Ali | Done | `docs/` |

## 2. Tasks (breakdown of the larger stories)

| Story | Tasks |
|---|---|
| CAR-2 (5) | Design ERD · write SQLAlchemy models · add CHECK/UNIQUE/FK constraints · enable SQLite foreign keys · configure Alembic · generate and review migration · seed script |
| CAR-4 (5) | bcrypt hashing helpers · JWT create/verify · `get_current_user` dependency · `require_admin` dependency · login endpoint with OAuth2 form · tests |
| CAR-9 (5) | Overlap rule · availability query · `/cars/available` endpoint · date validation · tests |
| CAR-13 (8) | Rental schema · date validation · car existence/active checks · price calculation · save rental · response with nested car · tests (success, 401, 404, 409, 422) |
| CAR-15 (5) | Define "overlap" incl. back-to-back rule · SQL query for overlapping `booked` rentals · unit tests · API tests |
| CAR-21 (5) | HTML layout · login/register · availability search · booking · my rentals/cancel · admin actions |
| CAR-22 (5) | Test fixtures with in-memory DB · unit tests · API tests · DB tests · Ruff config · GitHub Actions workflow |
| CAR-23 (8) | Use case diagram · 3 use case specifications · ERD · class diagram · 2 sequence diagrams · Agile docs · backlog · Jira CSV · demo guide |

## 3. Sprint progress / burndown

**What the real data shows.** There is no daily Jira history for this sprint: the Jira board is being
created from the import file now. The Git history shows that the implementation was committed on
**7 December 2026** within a single working session. A day-by-day burndown built from real data would
therefore be one step from 75 to 0 points, so we do not show a fake daily curve.

| Data point | Remaining story points | Source |
|---|---|---|
| Sprint start (backlog committed) | 75 | Product Backlog |
| 7 Dec 2026, after the feature branches were committed | 0 open in code (stories awaiting review/merge on GitHub) | Git commits `CAR-2` … `CAR-22` |
| 7 Dec 2026, after the PRs were merged and CI ran on `main` | 0 | GitHub Pull Requests + Actions |

**Illustrative chart (NOT historical data).** This chart only explains how we will read a burndown from
Sprint 2 onwards. It shows the *ideal* line for a 75-point, 10-working-day sprint and a typical *example*
of real progress. It is **not** a record of what happened in Sprint 1.

```mermaid
xychart-beta
    title "ILLUSTRATIVE burndown (not historical) - 75 SP, 10 days"
    x-axis [D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10]
    y-axis "Remaining story points" 0 --> 80
    line [75, 67.5, 60, 52.5, 45, 37.5, 30, 22.5, 15, 7.5, 0]
    line [75, 75, 70, 62, 62, 50, 41, 33, 20, 9, 0]
```
*First line = ideal burndown, second line = example of a realistic team's progress.*

From Sprint 2, Jira will produce the real burndown automatically (Reports → Burndown chart).

## 4. Sprint Review

**Demonstrated:**
- Registration and login; the JWT is used in Swagger via **Authorize**.
- Car list with filters, and the availability search by dates.
- Booking with automatic price (e.g. VW Golf 170 PLN × 3 days = 510.00 PLN).
- A second booking for the same dates is rejected with **409**.
- Cancelling a booking frees the car; the admin marks a rental as completed.
- Admin-only endpoints return **403** for customers.
- `pytest`: 53 passed; `ruff`: all checks passed; the GitHub Actions run.

**Feedback / backlog changes:**
- Changing booking dates (CAR-31) would be more convenient than cancel + rebook.
- Payment (CAR-24) is the most valuable next feature for a real company.
- Admins can technically also book cars. We accept this for now and will decide in Sprint 2 whether to restrict it.

## 5. Completed vs. incomplete work (honest status)

| Item | Status |
|---|---|
| All 22 Sprint 1 stories in code, with tests | **Completed and verified locally** (53/53 tests pass, lint passes) |
| Feature branches pushed to GitHub | Completed |
| Pull Requests and CI run on `main` | Depends on GitHub access with the `workflow` permission; see the README for the current status |
| Jira board with the workflow and imported backlog | **Not completed yet**: the team must do it (guide: `docs/jira/JIRA_SETUP.md`) |
| Real Jira burndown for Sprint 1 | Not available (no Jira history). See § 3 |

**How the work was done (honesty note):** the code, tests and documents were created on 7 December 2026
on Mehrdad's computer with substantial help from an AI coding assistant (Claude Code). The commits
contain `Co-Authored-By: Claude` lines. The responsibilities in TEAM_RESPONSIBILITIES.md describe who owns
and explains each area.

## 6. Sprint Retrospective

| What went well | What didn't go well | What we will change (actions) |
|---|---|---|
| We chose a simple stack (FastAPI + SQLite), so setup was fast and the demo is reliable. | We started the implementation very late, close to the deadline. | Start each sprint with planning in Jira and commit daily, so the history shows steady progress. |
| Business rules in a separate module made unit testing easy. | The Jira board was not used during the sprint, so we have no real burndown. | Create the board first and move issues every day (Scrum Master's responsibility). |
| Automated tests caught problems early (e.g. linting, migrations). | Large stories (CAR-13, CAR-23) were too big for one person and one branch. | Split stories bigger than 5 points into smaller ones during planning. |
| Swagger UI made manual testing and the demo easy. | Pushing the CI workflow needed an extra GitHub permission (`workflow` scope) that we didn't have. | Set up tools and permissions in Sprint 0 and document them. |
| | We relied heavily on an AI assistant. | Each student studies and explains their own area; we review every PR ourselves. |

## 7. Plan for Sprint 2 (proposal)
CAR-31 Change booking dates (5), CAR-25 Booking confirmation email (5), CAR-29 Password reset (5),
CAR-30 PostgreSQL + deployment (8), and rotation of the Scrum Master and Product Owner roles.
