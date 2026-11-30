"""Orchestrate ratio, trend, and risk analysis."""

from __future__ import annotations

from backend.app.engines.ratio_engine.calculator import RatioResult, calculate_ratios
from backend.app.engines.risk_engine.rules import RiskSignal, detect_risks
from backend.app.engines.trend_engine.analyzer import TrendPoint, build_trend_points, summarize_trends


class AnalysisService:
    def compute_ratios(self, fields: dict[str, float]) -> list[RatioResult]:
        return calculate_ratios(fields)

    def compute_trends(self, series: list[tuple[str, str, float | None]]) -> tuple[list[TrendPoint], str]:
        points = build_trend_points(series)
        return points, summarize_trends(points)

    def compute_risks(self, fields: dict[str, float]) -> list[RiskSignal]:
        ratios = {item.name: item.value for item in calculate_ratios(fields)}
        return detect_risks(ratios)
