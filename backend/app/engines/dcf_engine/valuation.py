"""Lightweight DCF valuation helpers for the platform skeleton."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DCFResult:
    enterprise_value: float
    equity_value: float
    implied_value_per_share: float | None
    projected_fcf: list[float]


def project_fcf(base_fcf: float, growth_rates: list[float]) -> list[float]:
    value = base_fcf
    projected: list[float] = []
    for growth in growth_rates:
        value *= 1.0 + growth
        projected.append(value)
    return projected


def dcf_value(
    projected_fcf: list[float],
    wacc: float,
    terminal_growth: float,
    net_debt: float = 0.0,
    shares_outstanding: float | None = None,
) -> DCFResult:
    if not projected_fcf:
        raise ValueError("projected_fcf must contain at least one value")
    if wacc <= terminal_growth:
        raise ValueError("wacc must be greater than terminal_growth")

    pv_fcf = sum(cf / ((1.0 + wacc) ** idx) for idx, cf in enumerate(projected_fcf, start=1))
    terminal = projected_fcf[-1] * (1.0 + terminal_growth) / (wacc - terminal_growth)
    pv_terminal = terminal / ((1.0 + wacc) ** len(projected_fcf))
    enterprise_value = pv_fcf + pv_terminal
    equity_value = enterprise_value - net_debt
    per_share = None if shares_outstanding in (None, 0) else equity_value / shares_outstanding
    return DCFResult(enterprise_value, equity_value, per_share, projected_fcf)
