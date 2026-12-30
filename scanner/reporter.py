
import json
from pathlib import Path
from datetime import datetime, timezone


REPORT_DIR = (
    Path(__file__).resolve().parent.parent / "reports"
)


def generate_report(results):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc)

    findings = sum(
        1 for result in results
        if result.get("security_analysis", {}).get(
            "potential_vulnerability"
        ) is True
    )

    inconclusive = sum(
        1 for result in results
        if result.get("status") != "completed"
        or result.get("http_status") != 200
    )

    report = {
        "project": "SQL Injection Scanner",
        "scan_date": timestamp.isoformat(),
        "target": "http://127.0.0.1:5000/products",
        "detection_method": "error-based",
        "summary": {
            "total_tests": len(results),
            "potential_findings": findings,
            "inconclusive_responses": inconclusive
        },
        "results": results
    }

    filename = (
        f"scan_report_{timestamp.strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    report_path = REPORT_DIR / filename

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_path
