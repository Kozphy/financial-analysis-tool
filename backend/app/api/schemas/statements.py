"""Statement schemas."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from .common import ValidationIssue


class StatementResponse(BaseModel):
    id: int
    company_id: int
    upload_id: int | None = None
    period: str
    statement_type: str
    status: str
    confidence: float | None = None
    fields: dict[str, float]
    field_confidence: dict[str, float] = Field(default_factory=dict)
    issues: list[ValidationIssue] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime | None = None


class StatementPatchRequest(BaseModel):
    fields: dict[str, float]
    status: str | None = Field(
        default="accepted",
        description="Optional status override after manual correction",
    )
    notes: str | None = None


class StatementListResponse(BaseModel):
    company_id: int
    statements: list[StatementResponse]
    meta: dict[str, Any] = Field(default_factory=dict)
