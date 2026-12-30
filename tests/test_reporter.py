
import json

from scanner import reporter


def test_report_creation(tmp_path, monkeypatch):
    monkeypatch.setattr(reporter, "REPORT_DIR", tmp_path)

    report_path = reporter.generate_report([])

    assert report_path.exists()
    assert report_path.suffix == ".json"


def test_report_summary(tmp_path, monkeypatch):
    monkeypatch.setattr(reporter, "REPORT_DIR", tmp_path)

    results = [
        {
            "status": "completed",
            "http_status": 200,
            "security_analysis": {
                "potential_vulnerability": False
            }
        },
        {
            "status": "completed",
            "http_status": 200,
            "security_analysis": {
                "potential_vulnerability": True
            }
        },
        {
            "status": "request_failed",
            "security_analysis": {
                "status": "inconclusive"
            }
        }
    ]

    report_path = reporter.generate_report(results)

    with report_path.open("r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["summary"]["total_tests"] == 3
    assert report["summary"]["potential_findings"] == 1
    assert report["summary"]["inconclusive_responses"] == 1


def test_report_metadata(tmp_path, monkeypatch):
    monkeypatch.setattr(reporter, "REPORT_DIR", tmp_path)

    report_path = reporter.generate_report([])

    with report_path.open("r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["project"] == "SQL Injection Scanner"
    assert report["detection_method"] == "error-based"
    assert "scan_date" in report
    assert "target" in report
    assert "results" in report


def test_report_preserves_results(tmp_path, monkeypatch):
    monkeypatch.setattr(reporter, "REPORT_DIR", tmp_path)

    results = [
        {
            "test_input": 2,
            "status": "completed",
            "http_status": 200,
            "record_count": 1,
            "security_analysis": {
                "potential_vulnerability": False
            }
        }
    ]

    report_path = reporter.generate_report(results)

    with report_path.open("r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["results"] == results
