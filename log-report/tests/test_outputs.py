import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open() as report_file:
        return json.load(report_file)


def test_report_is_valid_json_object():
    """Verifies success criterion 1: /app/report.json exists and is a valid JSON object."""
    assert REPORT_PATH.exists(), "no report.json found"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_request_and_client_totals():
    """Verifies success criterion 2: total_requests and unique_ips have the correct values."""
    report = load_report()
    assert report.get("total_requests") == 6
    assert report.get("unique_ips") == 3


def test_path_counts():
    """Verifies success criterion 3: path_counts maps each requested path to its count."""
    report = load_report()
    assert report.get("path_counts") == {
        "/about.html": 2,
        "/api/login": 1,
        "/index.html": 3,
    }


def test_top_path():
    """Verifies success criterion 4: top_path is the most frequently requested path."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
