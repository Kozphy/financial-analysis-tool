"""Ratio schemas."""

from __future__ import annotations

from pydantic import BaseModel


class RatioItem(BaseModel):
    name: str
    value: float | None
    formula: str
    source_fields: list[str]


class RatioResponse(BaseModel):
    company_id: int
    period: str | None = None
    ratios: list[RatioItem]
