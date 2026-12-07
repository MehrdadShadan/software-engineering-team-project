# Agile Methodology and Sprint 0

We use **Scrum**, adapted to a two-person team. Our Scrum tool is **GitHub Projects**: the
[Car Rental System Scrum Board](https://github.com/users/MehrdadShadan/projects/1), with every user story as a GitHub Issue. The course
suggests Jira, but creating a Jira site required a bank card, which we don't have. GitHub Projects supports
the same Scrum workflow (board columns, story points, priorities, sprints) and links stories directly to our
branches and Pull Requests. A Jira-ready CSV export of the backlog is kept in `docs/jira/` in case we
move to Jira later.

## 1. How we work

| Scrum element | How we do it in our team |
|---|---|
| Product Backlog | 32 user stories as [GitHub Issues](https://github.com/MehrdadShadan/software-engineering-team-project/issues) (key `CAR`), ordered by priority. See [PRODUCT_BACKLOG.md](PRODUCT_BACKLOG.md). |
| User stories | Format "As a ..., I want ..., so that ...", with BDD acceptance criteria (Given / When / Then). |
| Estimation | Fibonacci story points: 1, 2, 3, 5, 8, 13. We estimate together; if our numbers differ, we discuss and re-vote. |
| Sprint | Sprint 0 = preparation; Sprint 1 = first working version (MVP). |
| Sprint Planning | We choose stories from the top of the backlog, split them into tasks and agree on the sprint goal. |
| Daily Scrum | A short message or call: what I did, what I will do, what is blocking me. |
| Sprint Review | We demonstrate the working software (Swagger UI, web page, tests) and update the backlog. |
| Sprint Retrospective | What went well, what didn't, what we will change. See [SPRINT_1_REPORT.md](SPRINT_1_REPORT.md). |
| Roles | Scrum Master, Product Owner, QA/DevOps Lead - see [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md). |

## 2. Board workflow (GitHub Projects)

```
To Do  →  In Progress  →  Code Review / PR  →  QA / Testing  →  Done
```

| Column | Meaning | Who moves the issue here | Rule to enter the column |
|---|---|---|---|
| **To Do** | Selected for the sprint, not started. | Product Owner (planning) | Story has acceptance criteria and story points. |
| **In Progress** | Someone is working on it. | Developer | A feature branch `feature/CAR-<n>-<short-name>` is created. |
| **Code Review / PR** | Code is pushed and a Pull Request is open. | Developer | PR title starts with the issue key, e.g. `CAR-13 Book a car`. |
| **QA / Testing** | PR approved; tests and acceptance criteria are being checked. | Reviewer | CI pipeline is green; reviewer approved the PR. |
| **Done** | Meets the Definition of Done; PR merged into `main`. | QA / DevOps Lead | All points of the Definition of Done are met. |

Board: https://github.com/users/MehrdadShadan/projects/1

| Board element | How it is set up |
|---|---|
| Columns | The project's **Status** field: To Do, In Progress, Code Review / PR, QA / Testing, Done |
| User story | A GitHub Issue titled `CAR-<n> <title>`, with BDD acceptance criteria in the description |
| Story points | Number field **Story Points** (Fibonacci) |
| Priority | Field **Priority** (Highest, High, Medium, Low) and a `priority:` label |
| Sprint | Field **Sprint** and a GitHub **milestone** (Sprint 0, Sprint 1, Product Backlog) |
| Owner | Assignee and an `owner-ali` / `owner-mehrdad` label |
| Traceability | Each issue says `Implemented in: #<PR>`; the PR shows the branch and commits |

## 3. Definition of Done (DoD)

A user story is **Done** only when **all** of the following are true:

1. The code is on a feature branch named after the Jira issue and merged into `main` through a Pull Request.
2. Commit messages start with the Jira issue key (e.g. `CAR-13 Add booking endpoint`).
3. All acceptance criteria of the story are met and checked.
4. Automated tests exist for the new behaviour (successful **and** unsuccessful cases).
5. The GitHub Actions pipeline is green (Ruff lint + all Pytest tests pass).
6. Database changes are made through an Alembic migration (no manual table changes).
7. New endpoints are visible and testable in Swagger UI (`/docs`).
8. Documentation (README / docs) is updated if behaviour changed.
9. The Jira issue is moved to **Done**.

## 4. Definition of Ready (DoR)

A story can enter a sprint when it has: a clear user story sentence, BDD acceptance criteria, a story point
estimate, a priority, and no unresolved blocking questions.

---

# Sprint 0 - Project Preparation

**Sprint goal:** *"Agree on the project, the tools and the plan, and prepare a repository in which both of us
can start developing."*

## 5. Project idea and objectives
A web-based car rental system for a small rental company. Full description, objectives and requirements:
[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md).

## 6. Initial requirements
10 functional and 7 non-functional requirements are listed in
[PROJECT_OVERVIEW.md § 4](PROJECT_OVERVIEW.md#4-initial-requirements).

## 7. Technology selection
Python 3.12, FastAPI, SQLAlchemy, Alembic, SQLite, Pydantic, JWT + bcrypt, Pytest, Ruff, GitHub Actions,
GitHub Projects, PlantUML. Reasons for each choice: [PROJECT_OVERVIEW.md § 5](PROJECT_OVERVIEW.md#5-technology-selection).

**Why SQLite and not PostgreSQL?** SQLite is a full relational database (tables, primary and foreign keys,
constraints, SQL), but it is a single file and needs no server. That makes the setup and the live demo
reliable on any laptop. Because we use SQLAlchemy, switching to PostgreSQL later only means changing
`DATABASE_URL` (backlog item CAR-30).

## 8. Team responsibilities
See [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md).

## 9. Repository setup
- GitHub repository: `MehrdadShadan/software-engineering-team-project`, default branch `main`.
- Branch naming: `feature/CAR-<n>-<short-description>`, `docs/CAR-<n>-...`, `fix/CAR-<n>-...`
- Commit messages: `CAR-<n> <what was done, in imperative form>`
- Work reaches `main` only through Pull Requests.
- Folder structure:

```
app/            FastAPI application (models, schemas, routers, business rules)
alembic/        database migrations
tests/          automated tests (pytest)
docs/           documentation, UML diagrams, Jira-ready CSV export
.github/        CI pipeline (GitHub Actions)
```

## 10. Initial architecture
A single FastAPI application (a "modular monolith", not microservices) with three routers (auth, cars,
rentals), a separate business-rules module, SQLAlchemy models and one SQLite database.
Details: [ARCHITECTURE.md](ARCHITECTURE.md).

## 11. Database planning
Three entities were identified from the requirements: **User**, **Car** and **Rental**. A Rental connects
one User with one Car for a date range. Details and ERD: [DATABASE_DESIGN.md](DATABASE_DESIGN.md).

## 12. Initial UML planning
We planned the following diagrams (all stored as PlantUML in `docs/diagrams/src/`):

| Diagram | Purpose |
|---|---|
| Use case diagram | Who uses the system and for what (actors, include/extend). |
| ERD | Database tables, keys and relationships. |
| Domain class diagram | Main domain classes, attributes, relationships, inheritance. |
| Sequence diagrams | Log in, Book a car - the two most important flows. |

## 13. Sprint 0 deliverables

| Deliverable | Status |
|---|---|
| Project idea and requirements | Done - PROJECT_OVERVIEW.md |
| Technology selection | Done |
| Roles assigned | Done - TEAM_RESPONSIBILITIES.md |
| GitHub repository and structure (CAR-1) | Done |
| Product Backlog with estimates | Done - 32 stories |
| Definition of Done | Done - this document |
| Scrum board | Done - GitHub Projects board with the 5-column workflow (https://github.com/users/MehrdadShadan/projects/1) |
