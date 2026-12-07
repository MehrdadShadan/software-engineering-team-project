# Use Cases

## 1. Use case diagram

![Use case diagram](diagrams/rendered/use_case_diagram.png)

Source: [`diagrams/src/use_case_diagram.puml`](diagrams/src/use_case_diagram.puml) ·
SVG: [`diagrams/rendered/use_case_diagram.svg`](diagrams/rendered/use_case_diagram.svg)

### Actors
| Actor | Description |
|---|---|
| **Visitor** | Anyone using the system without logging in. Can register, log in, browse and search cars. |
| **Customer** | A registered user with role `customer`. Inherits everything a Visitor can do, and can book, view and cancel rentals. |
| **Administrator** | A user with role `admin`. Inherits Visitor's use cases and manages cars and rentals. |

### Relationships used
| Relationship | Where | Meaning |
|---|---|---|
| Generalisation | Customer → Visitor, Administrator → Visitor | A logged-in user can still do everything a visitor can do. |
| `<<include>>` | Book a car → Check car availability, Calculate total price, Authenticate with token | These steps **always** happen when a car is booked. |
| `<<include>>` | Search available cars → Check car availability | Searching always runs the availability check. |
| `<<include>>` | View my rentals / Manage cars / View all rentals / Complete rental → Authenticate with token | These functions always require a valid JWT. |
| `<<extend>>` | Filter cars → Browse cars; View car details → Browse cars | **Optional** behaviour the user may choose while browsing. |
| `<<extend>>` | Cancel booking → View my rentals; Cancel booking → View all rentals | Cancelling is optional and starts from a rental list. |

### Use case list
| ID | Use case | Actor(s) | API endpoint |
|---|---|---|---|
| UC-01 | Register account | Visitor | `POST /auth/register` |
| UC-02 | Log in | Visitor | `POST /auth/login` |
| UC-03 | Browse cars (+ filter, details) | Visitor | `GET /cars`, `GET /cars/{id}` |
| UC-04 | Search available cars for dates | Visitor | `GET /cars/available` |
| UC-05 | Book a car | Customer | `POST /rentals` |
| UC-06 | View my rentals | Customer | `GET /rentals/me` |
| UC-07 | Cancel booking | Customer, Administrator | `PATCH /rentals/{id}/cancel` |
| UC-08 | Manage cars | Administrator | `POST/PUT/DELETE /cars` |
| UC-09 | View all rentals | Administrator | `GET /rentals` |
| UC-10 | Complete rental | Administrator | `PATCH /rentals/{id}/complete` |

---

## 2. Use case specifications

We chose the three most important use cases: **Book a car** (the core business function), **Log in**
(needed for every protected function) and **Manage cars** (without cars nothing can be rented).

### UC-05: Book a car

| Field | Content |
|---|---|
| **Use Case ID** | UC-05 |
| **Name** | Book a car |
| **Primary Actor** | Customer |
| **Description** | A logged-in customer reserves a specific car for a pick-up date and a return date. The system checks that the car is free, calculates the price and saves the booking. |
| **Preconditions** | 1. The customer is registered and logged in (has a valid JWT). 2. At least one active car exists. |
| **Trigger** | The customer clicks **Book** next to a car on the web page, or calls `POST /rentals`. |
| **Postconditions (success)** | A new rental with status `booked` and the calculated total price is saved. The car is no longer shown as available for those dates. |
| **Postconditions (failure)** | No rental is created; the database is unchanged; the customer sees an error message. |
| **Related user stories** | CAR-13, CAR-14, CAR-15, CAR-9, CAR-4 |

**Main success scenario**
1. The customer enters a pick-up date and a return date and searches for available cars (UC-04).
2. The system shows the cars that are free for the whole period.
3. The customer chooses a car and clicks **Book**.
4. The system checks the customer's token (*include: Authenticate with token*).
5. The system checks that the pick-up date is not in the past and that the return date is after the pick-up date.
6. The system checks that the car exists and is active.
7. The system checks that the car has no other `booked` rental overlapping the period (*include: Check car availability*).
8. The system calculates the total price = number of days × daily price; the return day is not charged (*include: Calculate total price*).
9. The system saves the rental with status `booked`.
10. The system returns the rental (201 Created) and the page shows "Booked! Rental #id, total X PLN".

**Alternative flows**
- **A1 - Back-to-back booking (step 7):** the requested pick-up date equals the return date of another rental. This is **not** an overlap; the use case continues at step 8.
- **A2 - Booking without searching first (step 1):** the customer calls `POST /rentals` directly (e.g. in Swagger). The use case starts at step 4.

**Exception flows**
- **E1 - Not logged in / token invalid or expired (step 4):** the system returns **401 Unauthorized**. The use case ends.
- **E2 - Invalid dates (step 5):** pick-up date in the past or return date not after pick-up date → **422** with a message. The use case ends.
- **E3 - Car not found (step 6):** → **404 Not Found**.
- **E4 - Car inactive (step 6):** → **409 Conflict** "Car is not available for rent".
- **E5 - Car already booked (step 7):** → **409 Conflict** "Car is already booked for these dates". The customer may choose other dates or another car.

---

### UC-02: Log in

| Field | Content |
|---|---|
| **Use Case ID** | UC-02 |
| **Name** | Log in |
| **Primary Actor** | Visitor (registered user: Customer or Administrator) |
| **Description** | A registered user proves their identity with email and password and receives a JWT access token, which they send with every protected request. |
| **Preconditions** | The user has an account (UC-01 or seeded admin account). |
| **Trigger** | The user clicks **Log in** on the web page, or **Authorize** in Swagger UI, or calls `POST /auth/login`. |
| **Postconditions (success)** | The user holds a signed JWT valid for 60 minutes; protected endpoints accept their requests. |
| **Postconditions (failure)** | No token is issued. |
| **Related user stories** | CAR-4, CAR-5, CAR-3 |

**Main success scenario**
1. The user enters their email and password.
2. The client sends them to `POST /auth/login` (OAuth2 form: `username` = email).
3. The system looks up the user by email (case-insensitive).
4. The system checks the password against the stored bcrypt hash.
5. The system creates a JWT containing the user id and an expiry time, signed with the server's secret key.
6. The system returns `{ "access_token": "...", "token_type": "bearer" }`.
7. The client stores the token and sends it as `Authorization: Bearer <token>` with every protected request.

**Alternative flows**
- **A1 - New user:** the visitor has no account, so they first register (UC-01) and then continue at step 1. On the web page, **Register** logs the user in automatically after registration.

**Exception flows**
- **E1 - Unknown email (step 3):** → **401** "Incorrect email or password".
- **E2 - Wrong password (step 4):** → **401** with the **same** message as E1, so attackers can't find out which emails are registered.
- **E3 - Missing fields (step 2):** → **422** validation error.
- **E4 - Token expired later:** a protected request with an expired token returns **401** "Invalid or expired token". The user must log in again.

---

### UC-08: Manage cars

| Field | Content |
|---|---|
| **Use Case ID** | UC-08 |
| **Name** | Manage cars (add, edit, deactivate, delete) |
| **Primary Actor** | Administrator |
| **Description** | The administrator keeps the fleet up to date: adds new cars, changes details and prices, takes cars out of service and deletes cars added by mistake. |
| **Preconditions** | The administrator is logged in with an account whose role is `admin`. |
| **Trigger** | The administrator calls `POST /cars`, `PUT /cars/{id}` or `DELETE /cars/{id}` (in Swagger UI). |
| **Postconditions (success)** | The `cars` table reflects the change; customers immediately see the updated fleet. |
| **Postconditions (failure)** | The `cars` table is unchanged. |
| **Related user stories** | CAR-10, CAR-11, CAR-12 |

**Main success scenario (add a car)**
1. The administrator authorises in Swagger UI with the admin account.
2. The administrator sends the car data: brand, model, year, license plate, category, gearbox, seats, daily price.
3. The system checks the token and that the user's role is `admin` (*include: Authenticate with token*).
4. The system validates the data (e.g. price > 0, seats 1-9, category from the allowed list).
5. The system converts the license plate to upper case and saves the car with `is_active = true`.
6. The system returns the new car (201 Created). The car appears in `GET /cars`.

**Alternative flows**
- **A1 - Edit a car:** at step 2 the administrator sends `PUT /cars/{id}` with only the fields to change (e.g. `daily_price`). The system updates only those fields and returns the car (200).
- **A2 - Deactivate a car:** the administrator sends `PUT /cars/{id}` with `{"is_active": false}`. The car disappears from the list and cannot be booked; its rental history is kept.
- **A3 - Delete a car:** the administrator sends `DELETE /cars/{id}`. If the car has never been rented, it is deleted (204 No Content).

**Exception flows**
- **E1 - Not logged in (step 3):** → **401 Unauthorized**.
- **E2 - Logged in as customer (step 3):** → **403 Forbidden** "Admin access required".
- **E3 - Invalid data (step 4):** → **422** with the list of invalid fields.
- **E4 - Duplicate license plate (step 5 or A1):** → **409 Conflict**.
- **E5 - Car not found (A1, A2, A3):** → **404 Not Found**.
- **E6 - Delete a car with rental history (A3):** → **409 Conflict** "Car has rental history and cannot be deleted. Set is_active=false instead."
