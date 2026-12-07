"""API tests for booking, viewing, cancelling and completing rentals."""

from tests.conftest import future


def book(client, headers, car_id, start, end):
    return client.post(
        "/rentals", json={"car_id": car_id, "start_date": start, "end_date": end}, headers=headers
    )


def test_customer_can_book_car_and_price_is_calculated(client, customer_headers, car):
    response = book(client, customer_headers, car.id, future(1), future(4))  # 3 days x 150
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "booked"
    assert body["total_price"] == "450.00"
    assert body["car"]["model"] == "Corolla"


def test_booking_requires_login(client, car):
    response = client.post(
        "/rentals", json={"car_id": car.id, "start_date": future(1), "end_date": future(2)}
    )
    assert response.status_code == 401


def test_booking_in_the_past_is_rejected(client, customer_headers, car):
    assert book(client, customer_headers, car.id, future(-2), future(1)).status_code == 422


def test_booking_with_end_before_start_is_rejected(client, customer_headers, car):
    assert book(client, customer_headers, car.id, future(5), future(3)).status_code == 422


def test_booking_unknown_car_returns_404(client, customer_headers):
    assert book(client, customer_headers, 999, future(1), future(2)).status_code == 404


def test_double_booking_is_rejected(client, customer_headers, other_customer_headers, car):
    assert book(client, customer_headers, car.id, future(1), future(5)).status_code == 201
    response = book(client, other_customer_headers, car.id, future(3), future(7))
    assert response.status_code == 409


def test_back_to_back_booking_is_allowed(client, customer_headers, other_customer_headers, car):
    assert book(client, customer_headers, car.id, future(1), future(5)).status_code == 201
    assert book(client, other_customer_headers, car.id, future(5), future(7)).status_code == 201


def test_inactive_car_cannot_be_booked(client, admin_headers, customer_headers, car):
    client.put(f"/cars/{car.id}", json={"is_active": False}, headers=admin_headers)
    assert book(client, customer_headers, car.id, future(1), future(2)).status_code == 409


def test_my_rentals_shows_only_own_rentals(client, customer_headers, other_customer_headers, car):
    book(client, customer_headers, car.id, future(1), future(2))
    book(client, other_customer_headers, car.id, future(3), future(4))
    response = client.get("/rentals/me", headers=customer_headers)
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_customer_cannot_see_other_customers_rental(client, customer_headers, other_customer_headers, car):
    rental_id = book(client, customer_headers, car.id, future(1), future(2)).json()["id"]
    assert client.get(f"/rentals/{rental_id}", headers=other_customer_headers).status_code == 404


def test_customer_can_cancel_own_rental_and_car_becomes_free(
    client, customer_headers, other_customer_headers, car
):
    rental_id = book(client, customer_headers, car.id, future(1), future(5)).json()["id"]
    response = client.patch(f"/rentals/{rental_id}/cancel", headers=customer_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"
    # The same dates can now be booked by someone else.
    assert book(client, other_customer_headers, car.id, future(1), future(5)).status_code == 201


def test_cannot_cancel_twice(client, customer_headers, car):
    rental_id = book(client, customer_headers, car.id, future(1), future(2)).json()["id"]
    client.patch(f"/rentals/{rental_id}/cancel", headers=customer_headers)
    assert client.patch(f"/rentals/{rental_id}/cancel", headers=customer_headers).status_code == 409


def test_only_admin_can_list_all_rentals(client, admin_headers, customer_headers, car):
    book(client, customer_headers, car.id, future(1), future(2))
    assert client.get("/rentals", headers=customer_headers).status_code == 403
    response = client.get("/rentals", headers=admin_headers)
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_admin_can_complete_rental(client, admin_headers, customer_headers, car):
    rental_id = book(client, customer_headers, car.id, future(1), future(2)).json()["id"]
    assert client.patch(f"/rentals/{rental_id}/complete", headers=customer_headers).status_code == 403
    response = client.patch(f"/rentals/{rental_id}/complete", headers=admin_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
