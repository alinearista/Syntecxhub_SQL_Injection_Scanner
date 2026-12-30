
# Known SQL database error signatures
SQL_ERROR_SIGNATURES = (
    "sqlite3.operationalerror",
    "sql syntax error",
    "unrecognized token",
    "unterminated quoted string",
    "mysql syntax",
    "postgresql error",
    "ora-00933"
)


# Analyze HTTP response metrics
def analyze_response(response):
    if response is None:
        return {
            "status": "request_failed"
        }

    try:
        data = response.json()

        record_count = (
            len(data) if isinstance(data, list) else None
        )

        return {
            "status": "completed",
            "http_status": response.status_code,
            "response_time": response.elapsed.total_seconds(),
            "response_length": len(response.content),
            "record_count": record_count,
            "data": data
        }

    except ValueError:
        return {
            "status": "invalid_json",
            "http_status": response.status_code
        }


# Detect potential SQL error indicators
def detect_sql_errors(response_body):
    normalized_body = response_body.lower()

    matches = [
        signature
        for signature in SQL_ERROR_SIGNATURES
        if signature in normalized_body
    ]

    return {
        "potential_vulnerability": bool(matches),
        "matched_signatures": matches,
        "detection_method": "error-based"
    }


# Combine HTTP analysis and security detection
def inspect_response(response):
    analysis = analyze_response(response)

    if response is None:
        analysis["security_analysis"] = {
            "status": "inconclusive",
            "reason": "No HTTP response received"
        }

        return analysis

    analysis["security_analysis"] = detect_sql_errors(
        response.text
    )

    return analysis
