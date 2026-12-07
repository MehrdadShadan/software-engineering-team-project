"""API tests for the car fleet endpoints."""

from tests.conftest import future

NEW_CAR = {
    "brand": "Kia",
    "model": "Sportage",
    "year": 2022,
    "license_plate": "el 55555",
    "category": "suv",
    "transmission": "automatic",
    "seats": 5,
    "daily_price": 250.00,
}


def test_health_check(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_list_cars_is_public(client, car):
    response = client.get("/cars")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["brand"] == "Toyota"


def test_list_cars_filters_by_category(client, car):
    assert len(client.get("/cars", params={"category": "compact"}).json()) == 1
    assert len(client.get("/cars", params={"category": "luxury"}).json()) == 0


def test_get_car_not_found(client):
    assert client.get("/cars/999").status_code == 404


def test_admin_can_create_car(client, admin_headers):
    response = client.post("/cars", json=NEW_CAR, headers=admin_headers)
    assert response.status_code == 201
    assert response.json()["license_plate"] == "EL 55555"  # normalised to upper case
    assert response.json()["is_active"] is True


def test_customer_cannot_create_car(client, customer_headers):
    response = client.post("/cars", json=NEW_CAR, headers=customer_headers)
    assert response.status_code == 403


def test_anonymous_cannot_create_car(client):
    assert client.post("/cars", json=NEW_CAR).status_code == 401


def test_create_car_with_invalid_price_returns_422(client, admin_headers):
    response = client.post("/cars", json={**NEW_CAR, "daily_price": -10}, headers=admin_headers)
    assert response.status_code == 422


def test_create_car_duplicate_plate_returns_409(client, admin_headers):
    assert client.post("/cars", json=NEW_CAR, headers=admin_headers).status_code == 201
    assert client.post("/cars", json=NEW_CAR, headers=admin_headers).status_code == 409


def test_admin_can_update_car_price(client, admin_headers, car):
    response = client.put(f"/cars/{car.id}", json={"daily_price": 199.99}, headers=admin_headers)
    assert response.status_code == 200
    assert response.json()["daily_price"] == "199.99"
    assert response.json()["brand"] == "Toyota"  # unchanged fields stay the same


def test_inactive_car_is_hidden_from_list(client, admin_headers, car):
    client.put(f"/cars/{car.id}", json={"is_active": False}, headers=admin_headers)
    assert client.get("/cars").json() == []


def test_admin_can_delete_car_without_rentals(client, admin_headers, car):
    assert client.delete(f"/cars/{car.id}", headers=admin_headers).status_code == 204
    assert client.get(f"/cars/{car.id}").status_code == 404


def test_cannot_delete_car_with_rental_history(client, admin_headers, customer_headers, car):
    client.post(
        "/rentals",
        json={"car_id": car.id, "start_date": future(1), "end_date": future(3)},
        headers=customer_headers,
    )
    assert client.delete(f"/cars/{car.id}", headers=admin_headers).status_code == 409


def test_available_cars_excludes_booked_car(client, customer_headers, car):
    client.post(
        "/rentals",
        json={"car_id": car.id, "start_date": future(5), "end_date": future(10)},
        headers=customer_headers,
    )
    overlapping = client.get("/cars/available", params={"start_date": future(7), "end_date": future(8)})
    free = client.get("/cars/available", params={"start_date": future(10), "end_date": future(12)})
    assert overlapping.json() == []
    assert len(free.json()) == 1


def test_available_cars_rejects_bad_dates(client):
    response = client.get("/cars/available", params={"start_date": future(5), "end_date": future(2)})
    assert response.status_code == 422
