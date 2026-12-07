# Team Responsibilities

| | Name | Student ID |
|---|---|---|
| 1 | Ali Deniz Sen | 168629 |
| 2 | Mehrdad Shadan | 168755 |

## 1. Agile roles (temporary roles for Sprint 0 and Sprint 1)

| Role | Person | What it means in our team |
|---|---|---|
| **Scrum Master** | Mehrdad Shadan | Organises planning, daily check-ins, review and retrospective; removes blockers; keeps the Scrum board (GitHub Projects) up to date. |
| **Product Owner** | Ali Deniz Sen | Owns and prioritises the Product Backlog; writes acceptance criteria; accepts or rejects finished stories in the review. |
| **QA / DevOps Lead** | Ali Deniz Sen | Owns the CI pipeline and the test strategy; checks the Definition of Done before an issue moves to Done. |

We plan to **rotate** the Scrum Master and Product Owner roles in Sprint 2 so that both of us practise both roles.

**Why is the Product Owner also QA Lead?** In a two-person team every role is combined with development work.
The Product Owner writes the acceptance criteria, so checking them in QA is a natural fit. The Scrum Master
(Mehrdad) owns the repository and the board, so the process and the code workflow are in one place.

## 2. Responsibility matrix

**L** = lead (main responsibility), **S** = support / reviewer

| Responsibility | Ali Deniz Sen | Mehrdad Shadan |
|---|---|---|
| Scrum Master | - | **L** |
| Product Owner | **L** | - |
| QA / DevOps Lead | **L** | S |
| Backend development | S - car catalogue & fleet management (`app/routers/cars.py`) | **L** - authentication, rentals, business rules (`auth.py`, `rentals.py`, `security.py`, `rental_rules.py`) |
| Database | **L** - models, constraints, Alembic migrations, seed data | S - review of models |
| Testing | **L** - CI pipeline, API tests, database tests | S - unit tests for price and availability rules |
| UML documentation | **L** - use case diagram, use case specifications, ERD | S - domain class diagram, sequence diagrams |
| GitHub management | S - reviews Pull Requests | **L** - repository owner, branches, PR merging |
| Frontend (simple web page) | - | **L** |

## 3. User story ownership in Sprint 1

| Person | Stories | Story points |
|---|---|---|
| Ali Deniz Sen | CAR-2, CAR-6, CAR-7, CAR-8, CAR-9, CAR-10, CAR-11, CAR-12, CAR-22, CAR-23 | 36 |
| Mehrdad Shadan | CAR-3, CAR-4, CAR-5, CAR-13, CAR-14, CAR-15, CAR-16, CAR-17, CAR-18, CAR-19, CAR-20, CAR-21 | 39 |
| **Total** | 22 stories | **75** |

## 4. Assigned responsibility vs. current status

The tables above show **who is responsible** for each area: who must understand it, explain it and maintain it.

Current status:

- The GitHub repository was created by Mehrdad Shadan on 7 December 2026.
- The application code, tests, CI configuration, UML diagrams and documents were committed on
  **7 December 2026**.
- The Scrum board was created in GitHub Projects on 7 December 2026, with all 32 stories as issues.

Before the presentation, each student must **read, run and be able to explain** the parts they own
(see the matrix). [MIDTERM_DEMO_GUIDE.md](MIDTERM_DEMO_GUIDE.md) lists what each person presents.
