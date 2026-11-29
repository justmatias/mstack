from pathlib import Path

from .conftest import REPOSITORY_ROOT

VALID_DIRECTORY = REPOSITORY_ROOT / "fixtures" / "valid"


def test_scan_is_clean_when_fixtures_are_valid(scan_findings):
    findings = scan_findings(VALID_DIRECTORY)

    assert findings == []


def test_scan_reports_findings_when_a_fixture_is_invalid(
    scan_findings, invalid_file: Path
):
    assert scan_findings(invalid_file) != []
