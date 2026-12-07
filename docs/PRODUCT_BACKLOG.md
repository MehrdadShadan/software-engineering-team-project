# Product Backlog

Project: **Car Rental System** · Jira project key: **CAR** · Estimation: Fibonacci story points (1, 2, 3, 5, 8, 13)

The backlog is ordered by sprint and then by priority. Live version: [GitHub Issues](https://github.com/MehrdadShadan/software-engineering-team-project/issues) on the [Scrum board](https://github.com/users/MehrdadShadan/projects/1). The same stories are available as a Jira import file: [`jira/jira_backlog_import.csv`](jira/jira_backlog_import.csv) (see [`jira/JIRA_SETUP.md`](jira/JIRA_SETUP.md)).

**Priority scale:** Highest (must have for the MVP) → High → Medium → Low (nice to have).


## Summary - Sprint 0 (3 story points, 1 story)

| ID | Title | Epic | Priority | SP | Owner | Status |
|---|---|---|---|---|---|---|
| CAR-1 | Set up repository and project structure | Project Setup | Highest | 3 | Mehrdad Shadan | Done |

## Summary - Sprint 1 (75 story points, 22 stories)

| ID | Title | Epic | Priority | SP | Owner | Status |
|---|---|---|---|---|---|---|
| CAR-2 | Create database schema and migrations | Database | Highest | 5 | Ali Deniz Sen | Done |
| CAR-3 | Register a customer account | Authentication | Highest | 3 | Mehrdad Shadan | Done |
| CAR-4 | Log in and receive a token | Authentication | Highest | 5 | Mehrdad Shadan | Done |
| CAR-5 | View my profile | Authentication | Medium | 1 | Mehrdad Shadan | Done |
| CAR-6 | Browse the list of cars | Car Catalogue | High | 2 | Ali Deniz Sen | Done |
| CAR-7 | Filter cars | Car Catalogue | Medium | 2 | Ali Deniz Sen | Done |
| CAR-8 | View car details | Car Catalogue | Medium | 1 | Ali Deniz Sen | Done |
| CAR-9 | Search available cars for my dates | Car Catalogue | Highest | 5 | Ali Deniz Sen | Done |
| CAR-10 | Add a car to the fleet (admin) | Fleet Management | High | 3 | Ali Deniz Sen | Done |
| CAR-11 | Edit or deactivate a car (admin) | Fleet Management | High | 3 | Ali Deniz Sen | Done |
| CAR-12 | Delete a car (admin) | Fleet Management | Low | 2 | Ali Deniz Sen | Done |
| CAR-13 | Book a car | Rentals | Highest | 8 | Mehrdad Shadan | Done |
| CAR-14 | Calculate the rental price automatically | Rentals | High | 2 | Mehrdad Shadan | Done |
| CAR-15 | Prevent double booking | Rentals | Highest | 5 | Mehrdad Shadan | Done |
| CAR-16 | View my rentals | Rentals | High | 2 | Mehrdad Shadan | Done |
| CAR-17 | Cancel my booking | Rentals | High | 3 | Mehrdad Shadan | Done |
| CAR-18 | View all rentals (admin) | Rentals | Medium | 2 | Mehrdad Shadan | Done |
| CAR-19 | Complete a rental when the car is returned (admin) | Rentals | Medium | 2 | Mehrdad Shadan | Done |
| CAR-20 | Interactive API documentation | Quality & DevOps | High | 1 | Mehrdad Shadan | Done |
| CAR-21 | Simple web page for customers | Frontend | Medium | 5 | Mehrdad Shadan | Done |
| CAR-22 | Automated tests and CI pipeline | Quality & DevOps | Highest | 5 | Ali Deniz Sen | Done |
| CAR-23 | UML diagrams and project documentation | Documentation | High | 8 | Ali Deniz Sen | Done |

## Summary - Product Backlog (Sprint 2+) (55 story points, 9 stories)

| ID | Title | Epic | Priority | SP | Owner | Status |
|---|---|---|---|---|---|---|
| CAR-24 | Pay for a booking online | Payments | High | 13 | Mehrdad Shadan | To Do |
| CAR-25 | Receive a booking confirmation email | Notifications | Medium | 5 | Ali Deniz Sen | To Do |
| CAR-26 | Rate and review a car | Reviews | Low | 5 | Ali Deniz Sen | To Do |
| CAR-27 | Fleet utilisation and revenue report (admin) | Reporting | Medium | 8 | Ali Deniz Sen | To Do |
| CAR-28 | Car photos | Car Catalogue | Low | 3 | Ali Deniz Sen | To Do |
| CAR-29 | Reset a forgotten password | Authentication | Medium | 5 | Mehrdad Shadan | To Do |
| CAR-30 | Move to PostgreSQL and deploy | Quality & DevOps | Medium | 8 | Ali Deniz Sen | To Do |
| CAR-31 | Change the dates of my booking | Rentals | Medium | 5 | Mehrdad Shadan | To Do |
| CAR-32 | Block a user account (admin) | Administration | Low | 3 | Mehrdad Shadan | To Do |

**Total:** 32 user stories, 133 story points.


---

## User stories in detail

### CAR-1 - Set up repository and project structure

- **Epic:** Project Setup
- **Priority:** Highest · **Story points:** 3 · **Sprint:** Sprint 0
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `requirements.txt, pyproject.toml, app/config.py, app/database.py`

**User story:** As a development team member, I want a shared GitHub repository with a clear folder structure and pinned dependencies, so that both of us can run the same code on our own computers.

**Acceptance criteria (BDD):**

1. **Given** a new team member has cloned the repository  
   **When** they follow the README setup steps  
   **Then** the virtual environment is created and the application starts without errors

### CAR-2 - Create database schema and migrations

- **Epic:** Database
- **Priority:** Highest · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `app/models.py, alembic/versions/`

**User story:** As a development team member, I want the users, cars and rentals tables to be created by versioned migrations, so that every environment (laptops, CI) has exactly the same database structure.

**Acceptance criteria (BDD):**

1. **Given** an empty database  
   **When** I run `alembic upgrade head`  
   **Then** the tables users, cars and rentals exist with primary keys, foreign keys and check constraints
2. **Given** a rental that points to a car id that does not exist  
   **When** it is saved  
   **Then** the database rejects it with a foreign key error

### CAR-3 - Register a customer account

- **Epic:** Authentication
- **Priority:** Highest · **Story points:** 3 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `POST /auth/register`

**User story:** As a visitor, I want to create an account with my email, name and password, so that I can book cars under my own name.

**Acceptance criteria (BDD):**

1. **Given** I am not registered  
   **When** I send a valid email, full name and a password of at least 8 characters  
   **Then** my account is created with role 'customer' and I get 201 Created without the password in the response
2. **Given** the email is already registered  
   **When** I try to register again with it  
   **Then** I get 409 Conflict
3. **Given** my email is invalid or my password is shorter than 8 characters  
   **When** I submit the form  
   **Then** I get 422 with a validation message

### CAR-4 - Log in and receive a token

- **Epic:** Authentication
- **Priority:** Highest · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `POST /auth/login`

**User story:** As a registered user, I want to log in with my email and password, so that I can use the protected parts of the system.

**Acceptance criteria (BDD):**

1. **Given** I have an account  
   **When** I log in with the correct email and password  
   **Then** I receive a JWT access token valid for 60 minutes
2. **Given** I enter a wrong password or an unknown email  
   **When** I log in  
   **Then** I get 401 with the same generic message 'Incorrect email or password'

### CAR-5 - View my profile

- **Epic:** Authentication
- **Priority:** Medium · **Story points:** 1 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `GET /auth/me`

**User story:** As a logged-in user, I want to see my own account details, so that I know which account I am using.

**Acceptance criteria (BDD):**

1. **Given** I am logged in  
   **When** I request my profile  
   **Then** I see my id, email, full name and role
2. **Given** I send no token or an invalid token  
   **When** I request my profile  
   **Then** I get 401 Unauthorized

### CAR-6 - Browse the list of cars

- **Epic:** Car Catalogue
- **Priority:** High · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `GET /cars`

**User story:** As a visitor, I want to see the list of cars that can be rented with their daily price, so that I can choose a car that fits my needs and budget.

**Acceptance criteria (BDD):**

1. **Given** there are active and inactive cars in the fleet  
   **When** I open the car list  
   **Then** I see only the active cars, sorted from cheapest to most expensive

### CAR-7 - Filter cars

- **Epic:** Car Catalogue
- **Priority:** Medium · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `GET /cars?category=&transmission=&max_price=&min_seats=`

**User story:** As a visitor, I want to filter cars by category, gearbox, maximum price and minimum number of seats, so that I quickly find a suitable car.

**Acceptance criteria (BDD):**

1. **Given** the fleet contains compact and SUV cars  
   **When** I filter by category 'suv'  
   **Then** I see only SUVs
2. **Given** I set a maximum price of 200  
   **When** I open the list  
   **Then** no car with a daily price above 200 is shown

### CAR-8 - View car details

- **Epic:** Car Catalogue
- **Priority:** Medium · **Story points:** 1 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `GET /cars/{car_id}`

**User story:** As a visitor, I want to open the details of a single car, so that I can check its year, gearbox, seats and price.

**Acceptance criteria (BDD):**

1. **Given** a car with id 3 exists  
   **When** I request car 3  
   **Then** I see all its details
2. **Given** no car with id 999 exists  
   **When** I request car 999  
   **Then** I get 404 Not Found

### CAR-9 - Search available cars for my dates

- **Epic:** Car Catalogue
- **Priority:** Highest · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `GET /cars/available?start_date=&end_date=`

**User story:** As a visitor, I want to enter pick-up and return dates and see only the cars that are free, so that I don't try to book a car that is already taken.

**Acceptance criteria (BDD):**

1. **Given** a car is booked from day 5 to day 10  
   **When** I search for day 7 to day 8  
   **Then** that car is not in the results
2. **Given** the same booking  
   **When** I search from day 10 to day 12 (the return day)  
   **Then** the car is shown as available
3. **Given** my return date is before my pick-up date  
   **When** I search  
   **Then** I get 422 with an error message

### CAR-10 - Add a car to the fleet (admin)

- **Epic:** Fleet Management
- **Priority:** High · **Story points:** 3 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `POST /cars`

**User story:** As a administrator, I want to add a new car with its details and daily price, so that customers can rent it.

**Acceptance criteria (BDD):**

1. **Given** I am logged in as admin  
   **When** I send valid car data  
   **Then** the car is created and returned with 201
2. **Given** a car with the same license plate exists  
   **When** I add the car  
   **Then** I get 409 Conflict
3. **Given** I am a customer or not logged in  
   **When** I try to add a car  
   **Then** I get 403 or 401

### CAR-11 - Edit or deactivate a car (admin)

- **Epic:** Fleet Management
- **Priority:** High · **Story points:** 3 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `PUT /cars/{car_id}`

**User story:** As a administrator, I want to change a car's details or mark it as out of service, so that prices stay current and broken cars cannot be booked.

**Acceptance criteria (BDD):**

1. **Given** I am admin  
   **When** I change only the daily price  
   **Then** the price is updated and other fields stay the same
2. **Given** I set is_active to false  
   **When** a customer browses or tries to book that car  
   **Then** the car is hidden from the list and booking returns 409

### CAR-12 - Delete a car (admin)

- **Epic:** Fleet Management
- **Priority:** Low · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `DELETE /cars/{car_id}`

**User story:** As a administrator, I want to delete a car that was added by mistake, so that the fleet list stays clean.

**Acceptance criteria (BDD):**

1. **Given** the car has never been rented  
   **When** I delete it  
   **Then** it is removed and I get 204
2. **Given** the car has rental history  
   **When** I delete it  
   **Then** I get 409 and a message to deactivate it instead, so history is kept

### CAR-13 - Book a car

- **Epic:** Rentals
- **Priority:** Highest · **Story points:** 8 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `POST /rentals`

**User story:** As a customer, I want to book a car for a pick-up and return date, so that the car is reserved for me.

**Acceptance criteria (BDD):**

1. **Given** I am logged in and the car is free for my dates  
   **When** I book it  
   **Then** a rental with status 'booked' is created and I get 201
2. **Given** my pick-up date is in the past  
   **When** I book  
   **Then** I get 422
3. **Given** I am not logged in  
   **When** I book  
   **Then** I get 401

### CAR-14 - Calculate the rental price automatically

- **Epic:** Rentals
- **Priority:** High · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `app/rental_rules.py: calculate_total_price`

**User story:** As a customer, I want the total price to be calculated by the system, so that I know exactly how much I will pay.

**Acceptance criteria (BDD):**

1. **Given** a car costs 150 PLN per day  
   **When** I book it from the 10th to the 13th  
   **Then** the total price is 450.00 PLN (3 days; the return day is not charged)

### CAR-15 - Prevent double booking

- **Epic:** Rentals
- **Priority:** Highest · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `app/rental_rules.py: is_car_available`

**User story:** As a car rental company (Product Owner), I want the system to reject a booking that overlaps an existing booking for the same car, so that two customers are never promised the same car.

**Acceptance criteria (BDD):**

1. **Given** car A is booked from day 1 to day 5  
   **When** another customer books car A from day 3 to day 7  
   **Then** the booking is rejected with 409 'Car is already booked for these dates'
2. **Given** car A is booked from day 1 to day 5  
   **When** another customer books from day 5 to day 7  
   **Then** the booking succeeds (back-to-back is allowed)

### CAR-16 - View my rentals

- **Epic:** Rentals
- **Priority:** High · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `GET /rentals/me, GET /rentals/{rental_id}`

**User story:** As a customer, I want to see a list of my own rentals with dates, price and status, so that I can keep track of my bookings.

**Acceptance criteria (BDD):**

1. **Given** I and another customer both have rentals  
   **When** I open my rentals  
   **Then** I see only my own rentals
2. **Given** another customer's rental id  
   **When** I request it directly  
   **Then** I get 404 (I cannot see other people's data)

### CAR-17 - Cancel my booking

- **Epic:** Rentals
- **Priority:** High · **Story points:** 3 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `PATCH /rentals/{rental_id}/cancel`

**User story:** As a customer, I want to cancel a booking I no longer need, so that the car becomes free for other customers.

**Acceptance criteria (BDD):**

1. **Given** I have a rental with status 'booked'  
   **When** I cancel it  
   **Then** its status becomes 'cancelled' and the dates can be booked by someone else
2. **Given** the rental is already cancelled or completed  
   **When** I cancel it  
   **Then** I get 409 Conflict

### CAR-18 - View all rentals (admin)

- **Epic:** Rentals
- **Priority:** Medium · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `GET /rentals?rental_status=`

**User story:** As a administrator, I want to see all rentals of all customers, optionally filtered by status, so that I can plan the fleet.

**Acceptance criteria (BDD):**

1. **Given** there are rentals from several customers  
   **When** I, as admin, open all rentals  
   **Then** I see every rental
2. **Given** I am a customer  
   **When** I request all rentals  
   **Then** I get 403 Forbidden

### CAR-19 - Complete a rental when the car is returned (admin)

- **Epic:** Rentals
- **Priority:** Medium · **Story points:** 2 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `PATCH /rentals/{rental_id}/complete`

**User story:** As a administrator, I want to mark a rental as completed when the customer returns the car, so that rental history is accurate.

**Acceptance criteria (BDD):**

1. **Given** a rental is 'booked'  
   **When** I mark it as completed  
   **Then** its status becomes 'completed'
2. **Given** I am a customer  
   **When** I try to complete a rental  
   **Then** I get 403 Forbidden

### CAR-20 - Interactive API documentation

- **Epic:** Quality & DevOps
- **Priority:** High · **Story points:** 1 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `/docs, /openapi.json`

**User story:** As a developer or lecturer, I want live API documentation where I can try every endpoint, so that I can understand and test the API without reading the code.

**Acceptance criteria (BDD):**

1. **Given** the server is running  
   **When** I open http://localhost:8000/docs  
   **Then** Swagger UI lists all endpoints and I can log in with the Authorize button and call protected endpoints

### CAR-21 - Simple web page for customers

- **Epic:** Frontend
- **Priority:** Medium · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Mehrdad Shadan · **Status:** Done
- **Implementation / endpoint:** `app/static/index.html`

**User story:** As a customer, I want a simple web page to log in, search for free cars, book and cancel, so that I can use the service without technical tools like Swagger.

**Acceptance criteria (BDD):**

1. **Given** the server is running  
   **When** I open http://localhost:8000/  
   **Then** I can log in, search available cars for dates, book a car and see or cancel my rentals

### CAR-22 - Automated tests and CI pipeline

- **Epic:** Quality & DevOps
- **Priority:** Highest · **Story points:** 5 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `.github/workflows/ci.yml, tests/`

**User story:** As a development team member, I want tests and linting to run automatically on every push, so that we find bugs before they reach the main branch.

**Acceptance criteria (BDD):**

1. **Given** I push a commit to any branch  
   **When** GitHub Actions runs  
   **Then** dependencies are installed, Ruff lint passes, migrations apply and all Pytest tests pass
2. **Given** a test fails  
   **When** the pipeline runs  
   **Then** the run is marked as failed (red) on GitHub

### CAR-23 - UML diagrams and project documentation

- **Epic:** Documentation
- **Priority:** High · **Story points:** 8 · **Sprint:** Sprint 1
- **Suggested owner:** Ali Deniz Sen · **Status:** Done
- **Implementation / endpoint:** `docs/`

**User story:** As a lecturer / new team member, I want UML diagrams, use case specifications and design documents in the repository, so that I can understand the system's design quickly.

**Acceptance criteria (BDD):**

1. **Given** I open the docs folder  
   **When** I look for the design  
   **Then** I find the use case diagram, 3 use case specifications, ERD, class diagram and sequence diagrams

### CAR-24 - Pay for a booking online

- **Epic:** Payments
- **Priority:** High · **Story points:** 13 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Mehrdad Shadan · **Status:** To Do
- **Implementation / endpoint:** `Requires a payment provider sandbox`

**User story:** As a customer, I want to pay for my booking online by card, so that my reservation is guaranteed.

**Acceptance criteria (BDD):**

1. **Given** I have a booked rental  
   **When** I pay successfully  
   **Then** the rental is marked as paid
2. **Given** the payment fails  
   **When** I return to the app  
   **Then** the rental stays unpaid and I see an error

### CAR-25 - Receive a booking confirmation email

- **Epic:** Notifications
- **Priority:** Medium · **Story points:** 5 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Ali Deniz Sen · **Status:** To Do

**User story:** As a customer, I want to receive an email after booking or cancelling, so that I have a written confirmation.

**Acceptance criteria (BDD):**

1. **Given** I book a car  
   **When** the booking is saved  
   **Then** I receive an email with car, dates and total price

### CAR-26 - Rate and review a car

- **Epic:** Reviews
- **Priority:** Low · **Story points:** 5 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Ali Deniz Sen · **Status:** To Do

**User story:** As a customer, I want to rate a car from 1 to 5 after a completed rental, so that other customers can choose better cars.

**Acceptance criteria (BDD):**

1. **Given** my rental is completed  
   **When** I submit a rating of 4  
   **Then** the rating is saved and shown on the car
2. **Given** my rental is not completed  
   **When** I try to rate  
   **Then** I get 409

### CAR-27 - Fleet utilisation and revenue report (admin)

- **Epic:** Reporting
- **Priority:** Medium · **Story points:** 8 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Ali Deniz Sen · **Status:** To Do

**User story:** As a administrator, I want to see revenue and how often each car is rented per month, so that I can decide which cars to buy or sell.

**Acceptance criteria (BDD):**

1. **Given** there are completed rentals  
   **When** I open the report for a month  
   **Then** I see total revenue and number of rental days per car

### CAR-28 - Car photos

- **Epic:** Car Catalogue
- **Priority:** Low · **Story points:** 3 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Ali Deniz Sen · **Status:** To Do

**User story:** As a visitor, I want to see a photo of each car, so that I know what the car looks like.

**Acceptance criteria (BDD):**

1. **Given** an admin uploaded a photo  
   **When** I open the car details  
   **Then** the photo is displayed

### CAR-29 - Reset a forgotten password

- **Epic:** Authentication
- **Priority:** Medium · **Story points:** 5 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Mehrdad Shadan · **Status:** To Do

**User story:** As a registered user, I want to reset my password via an email link, so that I can get back into my account.

**Acceptance criteria (BDD):**

1. **Given** I forgot my password  
   **When** I request a reset and open the link  
   **Then** I can set a new password and log in with it

### CAR-30 - Move to PostgreSQL and deploy

- **Epic:** Quality & DevOps
- **Priority:** Medium · **Story points:** 8 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Ali Deniz Sen · **Status:** To Do

**User story:** As a development team member, I want to run the system on PostgreSQL on a hosted server, so that the system can be used by real users.

**Acceptance criteria (BDD):**

1. **Given** the app is deployed  
   **When** I open its public URL  
   **Then** the API and Swagger UI work with a PostgreSQL database

### CAR-31 - Change the dates of my booking

- **Epic:** Rentals
- **Priority:** Medium · **Story points:** 5 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Mehrdad Shadan · **Status:** To Do

**User story:** As a customer, I want to change the dates of an existing booking, so that I don't have to cancel and book again.

**Acceptance criteria (BDD):**

1. **Given** my booking is 'booked' and the car is free for the new dates  
   **When** I change the dates  
   **Then** the booking and its total price are updated
2. **Given** the car is taken for the new dates  
   **When** I change the dates  
   **Then** I get 409 and the old dates stay

### CAR-32 - Block a user account (admin)

- **Epic:** Administration
- **Priority:** Low · **Story points:** 3 · **Sprint:** Product Backlog (Sprint 2+)
- **Suggested owner:** Mehrdad Shadan · **Status:** To Do

**User story:** As a administrator, I want to block a customer who broke the rental rules, so that they cannot make new bookings.

**Acceptance criteria (BDD):**

1. **Given** a customer is blocked  
   **When** they try to log in  
   **Then** login is refused with a clear message

