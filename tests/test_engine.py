
import requests
from unittest.mock import Mock

from scanner.engine import fetch_response


def test_successful_request(monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = '[{"id": 2, "name": "Keyboard"}]'

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(requests, "get", mock_get)

    response = fetch_response(2)

    assert response is mock_response
    assert response.status_code == 200

    mock_get.assert_called_once_with(
        "http://127.0.0.1:5000/products",
        params={"id": 2},
        timeout=5,
        allow_redirects=False
    )


def test_connection_error(monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.ConnectionError(
            "Connection failed"
        )
    )

    monkeypatch.setattr(requests, "get", mock_get)

    response = fetch_response(2)

    assert response is None


def test_request_timeout(monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.Timeout(
            "Request timed out"
        )
    )

    monkeypatch.setattr(requests, "get", mock_get)

    response = fetch_response(2)

    assert response is None

