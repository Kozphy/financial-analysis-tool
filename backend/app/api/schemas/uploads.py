"""Upload schemas."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from .common import ValidationIssue


class UploadResponse(BaseModel):
    upload_id: int
    filename: str
    status: str
    company_id: int | None = None
    confidence: float | None = None
    parser_name: str | None = None
    needs_review: bool = False
    statement_ids: list[int] = Field(default_factory=list)
    created_at: datetime


class UploadStatusResponse(BaseModel):
    upload_id: int
    filename: str
    status: str
    company_id: int | None = None
    confidence: float | None = None
    parser_name: str | None = None
    needs_review: bool = False
    issues: list[ValidationIssue] = Field(default_factory=list)
    extraction: dict[str, Any] | None = None
    statement_ids: list[int] = Field(default_factory=list)
    created_at: datetime
