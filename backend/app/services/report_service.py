"""Report generation orchestration."""

from __future__ import annotations

from sqlalchemy.orm import Session

from backend.app.core.config import get_settings
from backend.app.engines.ai_analyst_engine.generator import AIAnalystEngine, AnalystContext
from backend.app.engines.reporting_engine.exporter import ReportingEngine
from backend.app.models import Report
from backend.app.repositories.company_repository import CompanyRepository


class ReportService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.companies = CompanyRepository(db)
        self.analyst = AIAnalystEngine()
        self.exporter = ReportingEngine(get_settings().report_storage_path)

    def create_draft(
        self,
        company_id: int,
        ratios: dict[str, float | None],
        risks: list[str],
        valuation_summary: str | None = None,
    ) -> Report:
        company = self.companies.get_company(company_id)
        if company is None:
            raise ValueError(f"Unknown company_id={company_id}")
        markdown = self.analyst.generate_markdown(
            AnalystContext(
                company_name=company.name,
                ratios=ratios,
                risks=risks,
                valuation_summary=valuation_summary,
            )
        )
        report = Report(
            company_id=company_id,
            title=f"{company.name} AI Analyst Draft",
            content_markdown=markdown,
            status="draft",
        )
        self.db.add(report)
        self.db.commit()
        self.db.refresh(report)
        self.exporter.write_markdown(report.id, markdown)
        return report
