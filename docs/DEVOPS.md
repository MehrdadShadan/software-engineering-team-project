# DevOps: Git Workflow and CI/CD

## 1. Git workflow (feature branches + Pull Requests)

```
main  ●──────────────●────────●────────●──── (always working, protected by CI)
        \           /  \      /  \      /
feature  ●──●──●───●    ●──●──●    ●──●
     CAR-13 commits     CAR-22       docs/CAR-23
```

1. Pick an issue on the [Scrum board](https://github.com/users/MehrdadShadan/projects/1) and move it to **In Progress**.
2. Create a branch from `main`, named with the issue key:
   ```bash
   git checkout main
   git pull
   git checkout -b feature/CAR-31-change-booking-dates
   ```
3. Commit small steps; every message starts with the issue key:
   ```bash
   git add app/routers/rentals.py
   git commit -m "CAR-31 Add endpoint to change booking dates"
   ```
4. Push and open a Pull Request; the PR title also starts with the issue key:
   ```bash
   git push -u origin feature/CAR-31-change-booking-dates
   gh pr create --title "CAR-31 Change booking dates" --body "Jira: CAR-31"
   ```
5. Move the issue to **Code Review / PR**. The teammate reviews the PR and CI runs automatically.
6. When CI is green and the review is approved, move the issue to **QA / Testing** and check the acceptance criteria.
7. Merge the PR into `main` (merge commit, so the feature branch stays visible in history) and move the issue to **Done**.

### Naming conventions
| Item | Pattern | Example |
|---|---|---|
| Feature branch | `feature/CAR-<n>-<short-name>` | `feature/CAR-13-rental-booking` |
| Documentation branch | `docs/CAR-<n>-<short-name>` | `docs/CAR-23-uml-and-agile-docs` |
| Bug fix branch | `fix/CAR-<n>-<short-name>` | `fix/CAR-40-price-rounding` |
| Commit | `CAR-<n> <imperative sentence>` | `CAR-15 Add availability rules` |
| Pull Request | `CAR-<n> <story title>` | `CAR-13 Book a car` |

### Branches in this repository (Sprint 0 + 1)
| Branch | Jira issues | Content |
|---|---|---|
| `feature/CAR-1-project-setup` | CAR-1 | Structure, dependencies, config, DB connection |
| `feature/CAR-2-database-schema` | CAR-2 | Models with constraints, Alembic migration |
| `feature/CAR-3-user-authentication` | CAR-3, CAR-4, CAR-5 | Schemas, bcrypt, JWT, auth endpoints, seed |
| `feature/CAR-6-car-catalogue` | CAR-6 … CAR-12 | Car endpoints incl. admin management |
| `feature/CAR-13-rental-booking` | CAR-13 … CAR-19 | Booking rules and rental endpoints |
| `feature/CAR-20-swagger-and-web-page` | CAR-20, CAR-21 | App entry point, Swagger, web page |
| `feature/CAR-22-ci-and-tests` | CAR-22 | Tests and GitHub Actions workflow |
| `docs/CAR-23-uml-and-agile-docs` | CAR-23 | UML diagrams, documentation, Jira-ready CSV |

### Traceability: Jira issue → branch → commit → PR → feature
Example for **CAR-15 Prevent double booking**:

| Step | Where to show it |
|---|---|
| Jira issue | `CAR-15` on the board, with acceptance criteria |
| Branch | `feature/CAR-13-rental-booking` (GitHub → Branches) |
| Commit | `CAR-14 CAR-15 Add price calculation and availability rules` (GitHub → Commits, or `git log --oneline --grep CAR-15`) |
| Pull Request | `CAR-13 Rental booking …` (GitHub → Pull requests → Closed) |
| Code | `app/rental_rules.py` → `is_car_available()` |
| Test | `test_double_booking_is_rejected`, `test_back_to_back_booking_is_allowed` |
| Running feature | Swagger: book the same car twice → second request returns **409** |

Useful commands:
```bash
git log --oneline --graph --all          # history with branches
git log --oneline --grep "CAR-15"        # all commits for one Jira issue
git branch -a                            # all local and remote branches
```

## 2. CI pipeline (GitHub Actions)

File: [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)

**When it runs:** on every push to any branch and on every Pull Request to `main`.

| Step | Command | Fails when |
|---|---|---|
| 1. Check out code | `actions/checkout@v4` | - |
| 2. Set up Python 3.12 | `actions/setup-python@v5` (with pip cache) | - |
| 3. Install dependencies | `pip install -r requirements.txt` | a package can't be installed |
| 4. Lint | `ruff check .` and `ruff format --check .` | style errors, unused imports, likely bugs, unformatted code |
| 5. Migrations | `alembic upgrade head` on a fresh SQLite database | a migration is broken |
| 6. Tests | `pytest` | any test fails |

**Where to see it:** GitHub → repository → **Actions** tab → choose a run → open the job
`lint-and-test` to see the log of each step. A green ✔ or red ✖ also appears next to every commit and PR.

**Status badge** (in the README): shows the result of the latest run on `main`.

### Running the same checks locally before pushing
```bash
ruff check . && ruff format --check . && pytest
ruff format .        # automatically fixes formatting
ruff check --fix .   # automatically fixes simple lint problems
```

## 3. Continuous Delivery (future)

In Sprint 1 we only have **Continuous Integration**. Deployment is planned in backlog item **CAR-30**
(PostgreSQL and a hosted server, e.g. Render or Railway). The pipeline would then get a deploy job that
runs only on `main` after the tests pass.

## 4. Secrets and configuration
- `SECRET_KEY` and `DATABASE_URL` come from environment variables (see `.env.example`).
- The default secret in `app/config.py` is for local development only. A real deployment must set its own.
- The database file `car_rental.db` and `.env` are in `.gitignore` and never committed.
