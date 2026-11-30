"""Structured JSON financial statement parser."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from backend.app.engines.upload_engine.normalize import canonical_field_name, parse_number
from backend.app.engines.upload_engine.schema import ExtractionResult, NormalizedPeriod, ValidationIssue
from backend.app.engines.upload_engine.validator import finalize_extraction


def _period_from_object(obj: dict[str, Any]) -> NormalizedPeriod | None:
    period = str(obj.get("period") or obj.get("source_period") or "").strip()
    if not period:
        return None

    raw_fields = obj.get("fields") if isinstance(obj.get("fields"), dict) else obj
    fields: dict[str, float] = {}
    confidence: dict[str, float] = {}
    for key, raw in raw_fields.items():
        if key in {"period", "source_period", "company", "company_name", "ticker", "fields", "statement_type"}:
            continue
        field_name = canonical_field_name(str(key))
        if field_name is None:
            continue
        value = parse_number(raw)
        if value is None:
            continue
        fields[field_name] = value
        confidence[field_name] = 0.97

    if not fields:
        return None
    return NormalizedPeriod(
        period=period,
        fields=fields,
        field_confidence=confidence,
        statement_type=str(obj.get("statement_type") or "combined"),
    )


def parse_json(path: Path, company_name: str | None = None) -> ExtractionResult:
    """Parse structured JSON statement payloads."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        result = ExtractionResult(
            company_name=company_name,
            periods=[],
            overall_confidence=0.0,
            parser_name="json",
        )
        result.issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message=f"Invalid JSON: {exc}",
            )
        )
        return finalize_extraction(result)

    detected_company = company_name
    periods: list[NormalizedPeriod] = []

    if isinstance(payload, dict):
        detected_company = detected_company or payload.get("company_name") or payload.get("company")
        if "periods" in payload and isinstance(payload["periods"], list):
            for item in payload["periods"]:
                if isinstance(item, dict):
                    period = _period_from_object(item)
                    if period is not None:
                        periods.append(period)
        else:
            period = _period_from_object(payload)
            if period is not None:
                periods.append(period)
    elif isinstance(payload, list):
        for item in payload:
            if isinstance(item, dict):
                if detected_company is None:
                    detected_company = item.get("company_name") or item.get("company")
                period = _period_from_object(item)
                if period is not None:
                    periods.append(period)

    return finalize_extraction(
        ExtractionResult(
            company_name=str(detected_company) if detected_company else None,
            periods=periods,
            overall_confidence=0.0,
            parser_name="json",
        )
    )
