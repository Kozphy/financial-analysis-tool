"""Unit tests for Phase 1 upload parsers."""

from __future__ import annotations

from pathlib import Path

from backend.app.engines.upload_engine.parser import UploadParser

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_wide_financials_csv() -> None:
    result = UploadParser().parse(DATA_DIR / "financials.csv", company_name="Demo Company")
    assert result.parser_name == "csv_wide_period"
    assert len(result.periods) == 8
    latest = result.periods[-1]
    assert latest.period == "2025-Q4"
    assert latest.fields["revenue"] == 1840000
    assert latest.fields["net_income"] == 372000
    assert result.overall_confidence >= 0.85
    assert result.needs_review is False


def test_parse_metric_long_apple_csv_flags_missing_core_fields() -> None:
    result = UploadParser().parse(DATA_DIR / "apple_fy2025_case.csv")
    assert result.parser_name == "csv_metric_long"
    assert len(result.periods) >= 1
    assert result.company_name == "Apple"
    assert any(issue.field == "current_assets" for issue in result.issues)
    assert result.needs_review is True


def test_parse_structured_json_fixture() -> None:
    result = UploadParser().parse(FIXTURES / "sample_statement.json")
    assert result.parser_name == "json"
    assert result.company_name == "Demo Company"
    assert len(result.periods) == 1
    assert result.periods[0].fields["revenue"] == 1840000
    assert result.overall_confidence >= 0.85
