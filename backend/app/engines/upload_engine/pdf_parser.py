"""First-pass PDF text extraction for labeled financial fields.

This is intentionally conservative: PDF layouts vary widely, so extracted
values are marked low-confidence and always routed to review.
"""

from __future__ import annotations

import re
from pathlib import Path

from backend.app.engines.upload_engine.normalize import canonical_field_name, parse_number
from backend.app.engines.upload_engine.schema import ExtractionResult, NormalizedPeriod, ValidationIssue
from backend.app.engines.upload_engine.validator import finalize_extraction

LABEL_PATTERN = re.compile(
    r"(?P<label>[A-Za-z][A-Za-z0-9 /_\-]{2,40})\s*[:=\-]?\s*"
    r"(?P<value>\(?-?\$?\d[\d,]*(?:\.\d+)?\)?)",
    re.MULTILINE,
)
PERIOD_PATTERN = re.compile(
    r"\b((?:FY|CY)?\s*20\d{2}(?:\s*Q[1-4])?|(?:20\d{2}-Q[1-4]))\b",
    re.IGNORECASE,
)


def parse_pdf(path: Path, company_name: str | None = None) -> ExtractionResult:
    """Extract labeled numbers from PDF text when pypdf is available."""
    try:
        from pypdf import PdfReader
    except ImportError:
        result = ExtractionResult(
            company_name=company_name,
            periods=[],
            overall_confidence=0.0,
            parser_name="pdf",
        )
        result.issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message="pypdf is not installed; cannot parse PDF uploads.",
            )
        )
        return finalize_extraction(result)

    try:
        reader = PdfReader(str(path))
        text_parts = [(page.extract_text() or "") for page in reader.pages]
        text = "\n".join(text_parts)
    except Exception as exc:  # noqa: BLE001
        result = ExtractionResult(
            company_name=company_name,
            periods=[],
            overall_confidence=0.0,
            parser_name="pdf",
        )
        result.issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message=f"Failed to read PDF: {exc}",
            )
        )
        return finalize_extraction(result)

    period_match = PERIOD_PATTERN.search(text)
    period = period_match.group(1).replace(" ", "") if period_match else "UNKNOWN"
    fields: dict[str, float] = {}
    confidence: dict[str, float] = {}

    for match in LABEL_PATTERN.finditer(text):
        field_name = canonical_field_name(match.group("label"))
        if field_name is None or field_name in fields:
            continue
        value = parse_number(match.group("value"))
        if value is None:
            continue
        fields[field_name] = value
        confidence[field_name] = 0.45  # OCR/layout-free text parse is low confidence

    periods: list[NormalizedPeriod] = []
    if fields:
        periods.append(
            NormalizedPeriod(
                period=period,
                fields=fields,
                field_confidence=confidence,
                statement_type="combined",
            )
        )

    result = ExtractionResult(
        company_name=company_name,
        periods=periods,
        overall_confidence=0.0,
        parser_name="pdf",
        raw_preview=text[:500] if text else None,
    )
    result.issues.append(
        ValidationIssue(
            field="_document",
            severity="warning",
            message="PDF extraction is first-pass only; review all mapped fields before analysis.",
        )
    )
    return finalize_extraction(result)
