
import pytest

from lab.app import app
from scanner.detector import detect_sql_errors


@pytest.fixture
def client():
    with app.test_client() as test_client:
        yield test_client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["status"] == "running"


@pytest.mark.parametrize(
    "product_id, expected_name",
    [
        (1, "Laptop"),
        (2, "Keyboard"),
        (3, "Mouse"),
        (4, "Monitor")
    ]
)
def test_valid_products(client, product_id, expected_name):
    response = client.get(
        "/products",
        query_string={"id": product_id}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1
    assert data[0]["id"] == product_id
    assert data[0]["name"] == expected_name


def test_nonexistent_product(client):
    response = client.get("/products?id=99")

    assert response.status_code == 200
    assert response.get_json() == []


def test_invalid_product_input(client):
    response = client.get("/products?id=abc")

    assert response.status_code == 200
    assert response.get_json() == []


def test_no_sql_error_exposure(client):
    response = client.get("/products?id=abc")

    result = detect_sql_errors(
        response.get_data(as_text=True)
    )

    assert result["potential_vulnerability"] is False
    assert result["matched_signatures"] == []
