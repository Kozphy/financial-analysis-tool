"""Report schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class ReportCreateRequest(BaseModel):
    company_id: int
    report_type: str = "investment_memo"
    include_dcf: bool = True
    include_risks: bool = True


class ReportResponse(BaseModel):
    id: int
    company_id: int
    title: str
    status: str
    content_markdown: str
    created_at: datetime

    model_config = {"from_attributes": True}
