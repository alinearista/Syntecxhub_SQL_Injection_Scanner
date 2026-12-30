from unittest.mock import Mock
from datetime import timedelta
from scanner.detector import analyze_response
import pytest

from scanner.detector import (
    detect_sql_errors,
    inspect_response
)


@pytest.mark.parametrize(
    "response_body",
    [
        "Product retrieved successfully",
        "500 Internal Server Error",
        "[]",
        ""
    ]
)
def test_normal_responses(response_body):
    result = detect_sql_errors(response_body)

    assert result["potential_vulnerability"] is False
    assert result["matched_signatures"] == []


@pytest.mark.parametrize(
    "response_body",
    [
        "SQLite3.OperationalError",
        "SQL syntax error",
        "Unrecognized token",
        "Unterminated quoted string",
        "MySQL syntax",
        "PostgreSQL error",
        "ORA-00933"
    ]
)
def test_sql_error_detection(response_body):
    result = detect_sql_errors(response_body)

    assert result["potential_vulnerability"] is True
    assert len(result["matched_signatures"]) >= 1


def test_multiple_signatures():
    result = detect_sql_errors(
        "SQLite3.OperationalError: unrecognized token"
    )

    assert len(result["matched_signatures"]) == 2


def test_failed_request():
    result = inspect_response(None)

    assert result["status"] == "request_failed"

    assert (
        result["security_analysis"]["status"]
        == "inconclusive"
    )

def test_successful_json_response():
    response = Mock()
    response.status_code = 200
    response.elapsed = timedelta(milliseconds=5)
    response.content = b'[{"id": 2}]'
    response.json.return_value = [{"id": 2}]

    result = analyze_response(response)

    assert result["status"] == "completed"
    assert result["http_status"] == 200
    assert result["record_count"] == 1
    assert result["response_time"] == 0.005
    assert result["response_length"] == len(response.content)
    assert result["data"] == [{"id": 2}]


def test_empty_json_response():
    response = Mock()
    response.status_code = 200
    response.elapsed = timedelta(milliseconds=5)
    response.content = b"[]"
    response.json.return_value = []

    result = analyze_response(response)

    assert result["record_count"] == 0
    assert result["data"] == []


def test_dictionary_response():
    response = Mock()
    response.status_code = 200
    response.elapsed = timedelta(milliseconds=5)
    response.content = b'{"status": "running"}'
    response.json.return_value = {"status": "running"}

    result = analyze_response(response)

    assert result["status"] == "completed"
    assert result["record_count"] is None


def test_invalid_json_response():
    response = Mock()
    response.status_code = 500
    response.json.side_effect = ValueError("Invalid JSON")

    result = analyze_response(response)

    assert result["status"] == "invalid_json"
    assert result["http_status"] == 500


def test_inspect_normal_response():
    response = Mock()
    response.status_code = 200
    response.elapsed = timedelta(milliseconds=5)
    response.content = b"[]"
    response.text = "[]"
    response.json.return_value = []

    result = inspect_response(response)

    assert result["status"] == "completed"
    assert result["record_count"] == 0
    assert result["security_analysis"][
        "potential_vulnerability"
    ] is False


def test_inspect_sql_error_response():
    response = Mock()
    response.status_code = 500
    response.text = (
        "SQLite3.OperationalError: unrecognized token"
    )
    response.json.side_effect = ValueError("Invalid JSON")

    result = inspect_response(response)

    assert result["http_status"] == 500
    assert result["security_analysis"][
        "potential_vulnerability"
    ] is True

    assert len(
        result["security_analysis"]["matched_signatures"]
    ) == 2
