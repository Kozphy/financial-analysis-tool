"""Trend schemas."""

from __future__ import annotations

from pydantic import BaseModel


class TrendPoint(BaseModel):
    period: str
    metric: str
    value: float | None
    change_pct: float | None = None


class TrendResponse(BaseModel):
    company_id: int
    points: list[TrendPoint]
    summary: str | None = None
