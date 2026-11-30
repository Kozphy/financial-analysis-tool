"""Excel financial statement parser."""

from __future__ import annotations

from pathlib import Path

from backend.app.engines.upload_engine.csv_parser import parse_csv
from backend.app.engines.upload_engine.schema import ExtractionResult
from backend.app.engines.upload_engine.validator import finalize_extraction


def parse_excel(path: Path, company_name: str | None = None) -> ExtractionResult:
    """Parse the first worksheet of an Excel workbook via pandas.

    Uses the same wide/metric detectors as CSV after converting the sheet.
    """
    from backend.app.engines.upload_engine.schema import ValidationIssue

    try:
        import pandas as pd
    except ImportError:
        result = ExtractionResult(
            company_name=company_name,
            periods=[],
            overall_confidence=0.0,
            parser_name="excel",
        )
        result.issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message="pandas/openpyxl are required to parse Excel uploads.",
            )
        )
        return finalize_extraction(result)

    try:
        frame = pd.read_excel(path)
    except Exception as exc:  # noqa: BLE001 - surface parse failure as validation
        result = ExtractionResult(
            company_name=company_name,
            periods=[],
            overall_confidence=0.0,
            parser_name="excel",
        )
        from backend.app.engines.upload_engine.schema import ValidationIssue

        result.issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message=f"Failed to read Excel file: {exc}",
            )
        )
        return finalize_extraction(result)

    temp_csv = path.with_suffix(".normalized.tmp.csv")
    try:
        frame.to_csv(temp_csv, index=False)
        result = parse_csv(temp_csv, company_name=company_name)
        result.parser_name = "excel"
        return result
    finally:
        if temp_csv.exists():
            temp_csv.unlink()
