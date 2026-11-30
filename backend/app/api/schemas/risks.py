"""Risk signal schemas."""

from __future__ import annotations

from pydantic import BaseModel


class RiskSignalResponse(BaseModel):
    company_id: int
    period: str
    signal_type: str
    severity: str
    reason: str
    metric_value: float | None = None
    recommendation: str | None = None
