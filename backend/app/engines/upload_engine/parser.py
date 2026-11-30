"""Upload parser orchestrator for Phase 1 statement ingestion."""

from __future__ import annotations

from pathlib import Path

from backend.app.engines.upload_engine.csv_parser import parse_csv
from backend.app.engines.upload_engine.excel_parser import parse_excel
from backend.app.engines.upload_engine.json_parser import parse_json
from backend.app.engines.upload_engine.pdf_parser import parse_pdf
from backend.app.engines.upload_engine.schema import ExtractionResult, ValidationIssue
from backend.app.engines.upload_engine.validator import finalize_extraction


class UploadParser:
    """Identify file type and extract structured financial fields."""

    supported_suffixes = {".pdf", ".csv", ".xlsx", ".xls", ".json"}

    def parse(self, path: Path, company_name: str | None = None) -> ExtractionResult:
        suffix = path.suffix.lower()
        if suffix not in self.supported_suffixes:
            result = ExtractionResult(
                company_name=company_name,
                periods=[],
                overall_confidence=0.0,
                parser_name="unsupported",
            )
            result.issues.append(
                ValidationIssue(
                    field="_document",
                    severity="error",
                    message=f"Unsupported file type: {suffix}",
                )
            )
            return finalize_extraction(result)

        if suffix == ".csv":
            return parse_csv(path, company_name=company_name)
        if suffix in {".xlsx", ".xls"}:
            return parse_excel(path, company_name=company_name)
        if suffix == ".json":
            return parse_json(path, company_name=company_name)
        if suffix == ".pdf":
            return parse_pdf(path, company_name=company_name)

        return finalize_extraction(
            ExtractionResult(
                company_name=company_name,
                periods=[],
                overall_confidence=0.0,
                parser_name="unknown",
            )
        )
