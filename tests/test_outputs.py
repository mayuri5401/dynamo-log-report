"""
Verifier for dynamo/log-report.

One test per instruction.md success criterion (criteria numbered 1-5).
Writes /logs/verifier/reward.txt and /logs/verifier/ctrf.json on completion.
"""
import json
import re
from collections import Counter
from pathlib import Path

import pytest

LOG_PATH = Path("/app/access.log")
OUT_PATH = Path("/app/out.json")

# ── ground truth derived from the log at test time ───────────────────────────

LINE_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[.*?\] "(?:\S+) (?P<path>\S+) \S+" \d+ \d+'
)


def _parse_log():
    ips, paths = [], []
    for line in LOG_PATH.read_text().splitlines():
        m = LINE_RE.match(line.strip())
        if m:
            ips.append(m.group("ip"))
            paths.append(m.group("path"))
    return ips, paths


_ips, _paths = _parse_log()
GT_TOTAL      = len(_paths)
GT_UNIQUE_IPS = len(set(_ips))
GT_TOP_PATH   = Counter(_paths).most_common(1)[0][0] if _paths else ""


# ── shared fixture ────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def report():
    """Load and return the parsed contents of /app/out.json."""
    # Criterion 5 (partial): file must exist at /app/out.json
    assert OUT_PATH.exists(), f"{OUT_PATH} does not exist"
    return json.loads(OUT_PATH.read_text())


# ── tests — one per success criterion ────────────────────────────────────────

def test_output_is_valid_json():
    """Criterion 5: /app/out.json must exist and be valid JSON."""
    assert OUT_PATH.exists(), f"{OUT_PATH} does not exist"
    try:
        json.loads(OUT_PATH.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"{OUT_PATH} is not valid JSON: {exc}")


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of parsed log lines."""
    assert "total_requests" in report, "Key 'total_requests' missing from out.json"
    assert isinstance(report["total_requests"], int), (
        f"total_requests must be an integer, got {type(report['total_requests']).__name__}"
    )
    assert report["total_requests"] == GT_TOTAL, (
        f"total_requests: expected {GT_TOTAL}, got {report['total_requests']}"
    )


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the count of distinct client IP addresses."""
    assert "unique_ips" in report, "Key 'unique_ips' missing from out.json"
    assert isinstance(report["unique_ips"], int), (
        f"unique_ips must be an integer, got {type(report['unique_ips']).__name__}"
    )
    assert report["unique_ips"] == GT_UNIQUE_IPS, (
        f"unique_ips: expected {GT_UNIQUE_IPS}, got {report['unique_ips']}"
    )


def test_top_path(report):
    """Criterion 4: top_path is the most-requested URL path in the log."""
    assert "top_path" in report, "Key 'top_path' missing from out.json"
    assert isinstance(report["top_path"], str), (
        f"top_path must be a string, got {type(report['top_path']).__name__}"
    )
    assert report["top_path"] == GT_TOP_PATH, (
        f"top_path: expected '{GT_TOP_PATH}', got '{report['top_path']}'"
    )


def test_no_extra_keys(report):
    """Criterion 5: out.json contains exactly the three required keys, nothing else."""
    expected = {"total_requests", "unique_ips", "top_path"}
    extra = set(report.keys()) - expected
    assert not extra, f"Unexpected keys in out.json: {extra}"
