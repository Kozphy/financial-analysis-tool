"""Explainable rule-based risk detection."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RiskSignal:
    signal_type: str
    severity: str
    reason: str
    metric_value: float | None
    recommendation: str


def detect_risks(ratios: dict[str, float | None]) -> list[RiskSignal]:
    """Emit deterministic risk signals from ratio outputs."""
    signals: list[RiskSignal] = []
    debt_ratio = ratios.get("debt_ratio")
    current_ratio = ratios.get("current_ratio")
    net_margin = ratios.get("net_margin")

    if debt_ratio is not None and debt_ratio >= 0.65:
        signals.append(
            RiskSignal(
                signal_type="HIGH_LEVERAGE",
                severity="HIGH",
                reason="Debt ratio is at or above 0.65.",
                metric_value=debt_ratio,
                recommendation="Review capital structure and covenant headroom.",
            )
        )
    elif debt_ratio is not None and debt_ratio >= 0.50:
        signals.append(
            RiskSignal(
                signal_type="HIGH_LEVERAGE",
                severity="MEDIUM",
                reason="Debt ratio is at or above 0.50.",
                metric_value=debt_ratio,
                recommendation="Monitor leverage trend next period.",
            )
        )

    if current_ratio is not None and current_ratio < 1.0:
        signals.append(
            RiskSignal(
                signal_type="LIQUIDITY_STRESS",
                severity="HIGH",
                reason="Current ratio is below 1.0.",
                metric_value=current_ratio,
                recommendation="Assess near-term liquidity and working capital.",
            )
        )

    if net_margin is not None and net_margin < 0:
        signals.append(
            RiskSignal(
                signal_type="NEGATIVE_PROFITABILITY",
                severity="MEDIUM",
                reason="Net margin is negative.",
                metric_value=net_margin,
                recommendation="Investigate margin drivers and cost structure.",
            )
        )
    return signals
