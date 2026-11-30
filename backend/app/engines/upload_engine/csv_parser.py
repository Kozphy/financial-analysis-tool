"""CSV financial statement parsers (wide and metric-long formats)."""

from __future__ import annotations

import csv
from pathlib import Path

from backend.app.engines.upload_engine.normalize import canonical_field_name, parse_number
from backend.app.engines.upload_engine.schema import ExtractionResult, NormalizedPeriod, ValidationIssue
from backend.app.engines.upload_engine.validator import finalize_extraction


def _detect_format(headers: list[str]) -> str:
    normalized = {h.strip().lower() for h in headers}
    if {"metric", "value_usd_millions"}.issubset(normalized) or (
        "metric" in normalized and any("value" in h for h in normalized)
    ):
        return "metric_long"
    if "period" in normalized:
        return "wide_period"
    return "unknown"


def _parse_wide_period(rows: list[dict[str, str]], company_name: str | None) -> ExtractionResult:
    periods: list[NormalizedPeriod] = []
    for row in rows:
        period_label = (row.get("period") or row.get("Period") or "").strip()
        if not period_label:
            continue
        fields: dict[str, float] = {}
        confidence: dict[str, float] = {}
        for key, raw in row.items():
            if key.lower() in {"period", "company", "company_name", "ticker"}:
                continue
            field_name = canonical_field_name(key)
            if field_name is None:
                continue
            value = parse_number(raw)
            if value is None:
                continue
            fields[field_name] = value
            confidence[field_name] = 0.95
        if fields:
            periods.append(
                NormalizedPeriod(
                    period=period_label,
                    fields=fields,
                    field_confidence=confidence,
                    statement_type="combined",
                )
            )
    return finalize_extraction(
        ExtractionResult(
            company_name=company_name,
            periods=periods,
            overall_confidence=0.0,
            parser_name="csv_wide_period",
        )
    )


def _parse_metric_long(rows: list[dict[str, str]], company_name: str | None) -> ExtractionResult:
    by_period: dict[str, dict[str, float]] = {}
    confidence_by_period: dict[str, dict[str, float]] = {}
    detected_company = company_name

    for row in rows:
        metric = row.get("metric") or row.get("Metric") or ""
        field_name = canonical_field_name(metric)
        if field_name is None:
            continue
        value_key = next(
            (k for k in row if "value" in k.lower()),
            None,
        )
        if value_key is None:
            continue
        value = parse_number(row.get(value_key))
        if value is None:
            continue
        period = (
            row.get("source_period")
            or row.get("period")
            or row.get("Period")
            or "UNKNOWN"
        ).strip()
        by_period.setdefault(period, {})[field_name] = value
        confidence_by_period.setdefault(period, {})[field_name] = 0.90
        if detected_company is None:
            notes = row.get("notes") or ""
            if "Apple" in notes:
                detected_company = "Apple"

    periods = [
        NormalizedPeriod(
            period=period,
            fields=fields,
            field_confidence=confidence_by_period.get(period, {}),
            statement_type="combined",
        )
        for period, fields in sorted(by_period.items())
    ]
    return finalize_extraction(
        ExtractionResult(
            company_name=detected_company,
            periods=periods,
            overall_confidence=0.0,
            parser_name="csv_metric_long",
        )
    )


def parse_csv(path: Path, company_name: str | None = None) -> ExtractionResult:
    """Parse a CSV statement file into normalized periods."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            result = ExtractionResult(
                company_name=company_name,
                periods=[],
                overall_confidence=0.0,
                parser_name="csv",
            )
            result.issues.append(
                ValidationIssue(
                    field="_document",
                    severity="error",
                    message="CSV file has no header row.",
                )
            )
            return finalize_extraction(result)
        rows = list(reader)
        fmt = _detect_format(list(reader.fieldnames))

    if fmt == "wide_period":
        # Prefer company column if present.
        if company_name is None and rows:
            company_name = (rows[0].get("company") or rows[0].get("company_name") or None)
        return _parse_wide_period(rows, company_name)
    if fmt == "metric_long":
        return _parse_metric_long(rows, company_name)

    result = ExtractionResult(
        company_name=company_name,
        periods=[],
        overall_confidence=0.0,
        parser_name="csv",
    )
    result.issues.append(
        ValidationIssue(
            field="_document",
            severity="error",
            message=(
                "Unrecognized CSV layout. Expected wide format with a 'period' column "
                "or metric-long format with 'metric' and value columns."
            ),
        )
    )
    return finalize_extraction(result)
