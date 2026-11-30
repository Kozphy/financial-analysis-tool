"""Shared schema models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    service: str
    status: str = "ok"
    version: str


class MessageResponse(BaseModel):
    message: str
    detail: str | None = None


class ValidationIssue(BaseModel):
    field: str
    severity: str = Field(description="info | warning | error")
    message: str
    period: str | None = None
