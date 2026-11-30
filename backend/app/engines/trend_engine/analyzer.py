"""Period-over-period trend analysis."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TrendPoint:
    period: str
    metric: str
    value: float | None
    change_pct: float | None


def build_trend_points(series: list[tuple[str, str, float | None]]) -> list[TrendPoint]:
    """Build trend points from ordered (period, metric, value) tuples."""
    points: list[TrendPoint] = []
    previous_by_metric: dict[str, float | None] = {}
    for period, metric, value in series:
        previous = previous_by_metric.get(metric)
        change = None
        if previous not in (None, 0) and value is not None:
            change = (value - previous) / previous
        points.append(TrendPoint(period=period, metric=metric, value=value, change_pct=change))
        previous_by_metric[metric] = value
    return points


def summarize_trends(points: list[TrendPoint]) -> str:
    """Create a short deterministic summary of the largest absolute change."""
    material = [p for p in points if p.change_pct is not None]
    if not material:
        return "Insufficient multi-period data for trend summary."
    top = max(material, key=lambda p: abs(p.change_pct or 0.0))
    direction = "increased" if (top.change_pct or 0) > 0 else "decreased"
    return f"{top.metric} {direction} by {abs(top.change_pct or 0):.1%} in {top.period}."
