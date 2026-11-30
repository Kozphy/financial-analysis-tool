"""Deterministic financial ratio calculations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RatioResult:
    name: str
    value: float | None
    formula: str
    source_fields: list[str]


def _safe_div(numerator: float | None, denominator: float | None) -> float | None:
    if numerator is None or denominator is None or denominator == 0:
        return None
    return numerator / denominator


def calculate_ratios(fields: dict[str, float]) -> list[RatioResult]:
    """Compute core ratios from normalized statement fields."""
    revenue = fields.get("revenue")
    cogs = fields.get("cost_of_revenue")
    opex = fields.get("operating_expenses")
    net_income = fields.get("net_income")
    current_assets = fields.get("current_assets")
    current_liabilities = fields.get("current_liabilities")
    total_assets = fields.get("total_assets")
    total_liabilities = fields.get("total_liabilities")

    gross_profit = None if revenue is None or cogs is None else revenue - cogs
    operating_income = None if gross_profit is None or opex is None else gross_profit - opex

    return [
        RatioResult("gross_margin", _safe_div(gross_profit, revenue), "(revenue - cogs) / revenue", ["revenue", "cost_of_revenue"]),
        RatioResult("operating_margin", _safe_div(operating_income, revenue), "operating_income / revenue", ["revenue", "cost_of_revenue", "operating_expenses"]),
        RatioResult("net_margin", _safe_div(net_income, revenue), "net_income / revenue", ["net_income", "revenue"]),
        RatioResult("current_ratio", _safe_div(current_assets, current_liabilities), "current_assets / current_liabilities", ["current_assets", "current_liabilities"]),
        RatioResult("debt_ratio", _safe_div(total_liabilities, total_assets), "total_liabilities / total_assets", ["total_liabilities", "total_assets"]),
    ]
