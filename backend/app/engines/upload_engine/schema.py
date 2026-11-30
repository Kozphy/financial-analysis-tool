"""Normalized financial statement schema for Phase 1 ingestion."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

# Minimum viable fields for ratio analysis (aligned with docs/data_dictionary.md).
CORE_FIELDS: tuple[str, ...] = (
    "revenue",
    "cost_of_revenue",
    "operating_expenses",
    "net_income",
    "current_assets",
    "current_liabilities",
    "total_assets",
    "total_liabilities",
)

# Optional fields useful for DCF / cash analysis in later phases.
OPTIONAL_FIELDS: tuple[str, ...] = (
    "gross_profit",
    "operating_income",
    "ebitda",
    "cash_and_equivalents",
    "cash_from_operations",
    "capital_expenditures",
    "free_cash_flow",
    "total_debt",
    "net_debt",
    "shares_outstanding",
)

ALL_NUMERIC_FIELDS: tuple[str, ...] = CORE_FIELDS + OPTIONAL_FIELDS

# Common label aliases → canonical field names.
FIELD_ALIASES: dict[str, str] = {
    "revenue": "revenue",
    "total_revenue": "revenue",
    "net_sales": "revenue",
    "sales": "revenue",
    "cost_of_revenue": "cost_of_revenue",
    "cost_of_goods_sold": "cost_of_revenue",
    "cogs": "cost_of_revenue",
    "cost_of_sales": "cost_of_revenue",
    "operating_expenses": "operating_expenses",
    "opex": "operating_expenses",
    "operating_expense": "operating_expenses",
    "net_income": "net_income",
    "net_profit": "net_income",
    "profit_for_the_period": "net_income",
    "current_assets": "current_assets",
    "total_current_assets": "current_assets",
    "current_liabilities": "current_liabilities",
    "total_current_liabilities": "current_liabilities",
    "total_assets": "total_assets",
    "total_liabilities": "total_liabilities",
    "gross_profit": "gross_profit",
    "operating_income": "operating_income",
    "operating_profit": "operating_income",
    "ebitda": "ebitda",
    "cash_and_equivalents": "cash_and_equivalents",
    "cash": "cash_and_equivalents",
    "cash_from_operations": "cash_from_operations",
    "operating_cash_flow": "cash_from_operations",
    "cfo": "cash_from_operations",
    "capital_expenditures": "capital_expenditures",
    "capex": "capital_expenditures",
    "free_cash_flow": "free_cash_flow",
    "free_cash_flow_proxy": "free_cash_flow",
    "fcf": "free_cash_flow",
    "total_debt": "total_debt",
    "net_debt": "net_debt",
    "shares_outstanding": "shares_outstanding",
    "shares_outstanding_millions": "shares_outstanding",
}

LOW_CONFIDENCE_THRESHOLD = 0.70
REVIEW_CONFIDENCE_THRESHOLD = 0.85


@dataclass
class FieldExtraction:
    """Single normalized numeric field with confidence metadata."""

    name: str
    value: float | None
    confidence: float
    source_label: str | None = None


@dataclass
class ValidationIssue:
    """Machine-readable validation finding for an upload or statement."""

    field: str
    severity: str  # info | warning | error
    message: str
    period: str | None = None


@dataclass
class NormalizedPeriod:
    """One reporting period of normalized statement data."""

    period: str
    fields: dict[str, float]
    field_confidence: dict[str, float] = field(default_factory=dict)
    statement_type: str = "combined"
    issues: list[ValidationIssue] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "period": self.period,
            "statement_type": self.statement_type,
            "fields": self.fields,
            "field_confidence": self.field_confidence,
            "issues": [
                {
                    "field": issue.field,
                    "severity": issue.severity,
                    "message": issue.message,
                    "period": issue.period,
                }
                for issue in self.issues
            ],
        }


@dataclass
class ExtractionResult:
    """Full parser output for one uploaded file."""

    company_name: str | None
    periods: list[NormalizedPeriod]
    overall_confidence: float
    issues: list[ValidationIssue] = field(default_factory=list)
    parser_name: str = "unknown"
    raw_preview: str | None = None

    @property
    def needs_review(self) -> bool:
        if self.overall_confidence < REVIEW_CONFIDENCE_THRESHOLD:
            return True
        return any(issue.severity in {"warning", "error"} for issue in self.issues)

    def to_dict(self) -> dict[str, Any]:
        return {
            "company_name": self.company_name,
            "overall_confidence": self.overall_confidence,
            "parser_name": self.parser_name,
            "needs_review": self.needs_review,
            "periods": [period.to_dict() for period in self.periods],
            "issues": [
                {
                    "field": issue.field,
                    "severity": issue.severity,
                    "message": issue.message,
                    "period": issue.period,
                }
                for issue in self.issues
            ],
            "raw_preview": self.raw_preview,
        }
