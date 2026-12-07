# Jira Setup Guide

> **Note:** we currently use **GitHub Projects** as our Scrum board (https://github.com/users/MehrdadShadan/projects/1), because creating a Jira site required a bank card. This file and the CSV stay here so the backlog can be moved to Jira later if needed.

The Jira board has **not** been created yet: we had no access to your Jira account. This guide takes
about 15-20 minutes. The import file is [`jira_backlog_import.csv`](jira_backlog_import.csv): 32 user
stories with descriptions, BDD acceptance criteria, priorities, story points, sprint names and labels.

## 1. Create the project

1. Go to https://www.atlassian.com/software/jira/free, sign in, and create a free site (if you don't have one).
2. **Projects → Create project → Scrum** (Software development → Scrum).
3. Choose **Company-managed** (it gives the most import options; team-managed also works).
4. Name: `Car Rental System`, **Key: `CAR`** (important: the key is used in all branches and commits).
5. Invite your teammate: **Settings (⚙) → User management → Invite users** (or the "+" in the project's People page).

## 2. Configure the workflow and the board columns

Required workflow: **To Do → In Progress → Code Review / PR → QA / Testing → Done**

**Company-managed project:**
1. Project settings → **Workflows** → edit the workflow → add statuses `Code Review / PR`
   (category *In Progress*) and `QA / Testing` (category *In Progress*). Allow transitions from any status (simplest option) → **Publish**.
2. Board → **⋯ → Board settings → Columns** → create columns in this order and map one status to each:
   `To Do` | `In Progress` | `Code Review / PR` | `QA / Testing` | `Done`.

**Team-managed project (simpler):**
1. Open the board → **⋯ → Manage workflow** (or "+ Add column" on the board).
2. Add the columns `Code Review / PR` and `QA / Testing` between *In Progress* and *Done*.

## 3. Create the sprints

In the **Backlog** view, click **Create sprint** twice and rename them:
- `CAR Sprint 0` - goal: *Agree on the project, tools and plan; prepare the repository.*
- `CAR Sprint 1` - goal: *Deliver a working MVP: authentication, car catalogue, booking with price calculation and double-booking protection, documented in Swagger and covered by automated tests.*

## 4. Import the backlog from CSV

1. **Company-managed:** ⚙ (top right) → **System → External System Import → CSV**.
   **Team-managed:** in the project, **⋯ (top right of the backlog) → Import issues**.
2. Upload `docs/jira/jira_backlog_import.csv` (encoding UTF-8, delimiter `,`).
3. Choose the project **Car Rental System (CAR)**.
4. Map the fields:

| CSV column | Jira field |
|---|---|
| Summary | Summary |
| Issue Type | Issue Type |
| Description | Description |
| Priority | Priority |
| Story Points | Story Points (or *Story point estimate* in team-managed) |
| Sprint | Sprint |
| Labels (both columns) | Labels |
| Status | Status (map `Done` → Done, `To Do` → To Do) |

5. Start the import. If **Sprint** or **Status** mapping causes an error, uncheck these two columns and
   set them by hand after the import (bulk change: select issues → **⋯ → Bulk change**).

> Import into an **empty** project in the given order, so that Jira's keys (CAR-1, CAR-2, …) match the
> IDs used in our documents and Git branches. Each description also contains `Original ID: CAR-n` to check.

## 5. After the import

1. **Assign people:** filter by label `owner-ali` / `owner-mehrdad` and bulk-assign the issues.
2. **Order the backlog** by priority (drag and drop) - the CSV is already in priority/sprint order.
3. **Sprint 1:** start the sprint (Backlog → *Start sprint*). Then:
   - The stories CAR-2 … CAR-23 are finished in code. Move each one through the columns
     (*In Progress → Code Review / PR → QA / Testing → Done*) **while you review its PR on GitHub**.
     This is truthful: you are now doing the review and QA steps.
   - Complete Sprint 0 first (it contains only CAR-1).
4. **Connect GitHub to Jira (recommended, free):** Jira → **Apps → Explore more apps → "GitHub for Jira"**
   → connect the repository. Branches, commits and PRs that contain `CAR-<n>` then appear in the
   **Development** panel of each issue. This is the easiest way to *show* traceability during the presentation.
5. **Reports:** Jira → **Reports → Burndown chart / Sprint report / Velocity chart**.
   These charts use only real Jira history, starting from the moment you start the sprint.

## 6. What NOT to do
Don't change issue dates or fake history in Jira. If the lecturer asks, say what happened: the backlog
was prepared as a file and imported, and the board history starts on the day of import.
