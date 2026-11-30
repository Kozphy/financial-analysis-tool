"""Validation and confidence scoring for extracted statements."""

from __future__ import annotations

from backend.app.engines.upload_engine.schema import (
    CORE_FIELDS,
    LOW_CONFIDENCE_THRESHOLD,
    ExtractionResult,
    NormalizedPeriod,
    ValidationIssue,
)


def validate_period(period: NormalizedPeriod) -> list[ValidationIssue]:
    """Validate one period against the MVP core-field contract."""
    issues: list[ValidationIssue] = []
    for field_name in CORE_FIELDS:
        if field_name not in period.fields:
            issues.append(
                ValidationIssue(
                    field=field_name,
                    severity="warning",
                    message=f"Missing core field '{field_name}'.",
                    period=period.period,
                )
            )
            continue
        confidence = period.field_confidence.get(field_name, 1.0)
        if confidence < LOW_CONFIDENCE_THRESHOLD:
            issues.append(
                ValidationIssue(
                    field=field_name,
                    severity="warning",
                    message=(
                        f"Low-confidence extraction for '{field_name}' "
                        f"({confidence:.0%}). Please review."
                    ),
                    period=period.period,
                )
            )

    revenue = period.fields.get("revenue")
    cogs = period.fields.get("cost_of_revenue")
    if revenue is not None and cogs is not None and cogs > revenue:
        issues.append(
            ValidationIssue(
                field="cost_of_revenue",
                severity="warning",
                message="cost_of_revenue exceeds revenue; verify mapping.",
                period=period.period,
            )
        )

    assets = period.fields.get("total_assets")
    liabilities = period.fields.get("total_liabilities")
    if assets is not None and liabilities is not None and liabilities > assets * 1.5:
        issues.append(
            ValidationIssue(
                field="total_liabilities",
                severity="info",
                message="Liabilities are unusually high vs total assets.",
                period=period.period,
            )
        )
    return issues


def score_period_confidence(period: NormalizedPeriod) -> float:
    """Score a period from core-field coverage and per-field confidence."""
    if not CORE_FIELDS:
        return 0.0
    scores: list[float] = []
    for field_name in CORE_FIELDS:
        if field_name not in period.fields:
            scores.append(0.0)
            continue
        scores.append(period.field_confidence.get(field_name, 0.9))
    optional_bonus = min(0.05 * len([f for f in period.fields if f not in CORE_FIELDS]), 0.1)
    base = sum(scores) / len(scores)
    return min(1.0, base + optional_bonus)


def finalize_extraction(result: ExtractionResult) -> ExtractionResult:
    """Attach period issues and recompute overall confidence."""
    all_issues = list(result.issues)
    period_scores: list[float] = []
    for period in result.periods:
        period_issues = validate_period(period)
        period.issues = period_issues
        all_issues.extend(period_issues)
        period_scores.append(score_period_confidence(period))

    if not result.periods:
        all_issues.append(
            ValidationIssue(
                field="_document",
                severity="error",
                message="No reporting periods were extracted from the upload.",
            )
        )
        result.overall_confidence = 0.0
    else:
        result.overall_confidence = sum(period_scores) / len(period_scores)

    if result.company_name is None:
        all_issues.append(
            ValidationIssue(
                field="company_name",
                severity="info",
                message="Company name was not detected; associate the upload with a company.",
            )
        )

    result.issues = all_issues
    return result
