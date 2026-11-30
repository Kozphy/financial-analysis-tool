"""DCF schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class DCFAssumptionsRequest(BaseModel):
    revenue_growth: list[float] = Field(default_factory=lambda: [0.05, 0.04, 0.03, 0.03, 0.02])
    wacc: float = 0.08
    terminal_growth: float = 0.025
    tax_rate: float = 0.21
    base_fcf: float | None = None
    net_debt: float = 0.0
    shares_outstanding: float | None = None


class DCFResultResponse(BaseModel):
    company_id: int
    enterprise_value: float
    equity_value: float
    implied_value_per_share: float | None
    projected_fcf: list[float]
    assumptions: DCFAssumptionsRequest
