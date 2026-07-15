import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth for environment/access.log: 6 requests, 3 distinct client IPs,
# and /index.html requested 3 times (more than any other path).
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_has_required_keys():
    """The report is valid JSON with all required keys."""
    report = _load_report()
    for key in EXPECTED:
        assert key in report, f"report.json is missing required key '{key}'"


def test_total_requests_correct():
    """total_requests matches the number of log lines in access.log."""
    report = _load_report()
    assert report["total_requests"] == EXPECTED["total_requests"], (
        f"expected total_requests={EXPECTED['total_requests']}, "
        f"got {report['total_requests']}"
    )


def test_unique_ips_correct():
    """unique_ips matches the number of distinct client IPs in access.log."""
    report = _load_report()
    assert report["unique_ips"] == EXPECTED["unique_ips"], (
        f"expected unique_ips={EXPECTED['unique_ips']}, got {report['unique_ips']}"
    )


def test_top_path_correct():
    """top_path matches the most-requested path in access.log."""
    report = _load_report()
    assert report["top_path"] == EXPECTED["top_path"], (
        f"expected top_path={EXPECTED['top_path']!r}, got {report['top_path']!r}"
    )
