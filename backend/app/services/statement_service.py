"""Statement query and correction service."""

from __future__ import annotations

import json

from sqlalchemy.orm import Session

from backend.app.models import Statement
from backend.app.repositories.company_repository import CompanyRepository
from backend.app.repositories.statement_repository import StatementRepository


class StatementService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.companies = CompanyRepository(db)
        self.statements = StatementRepository(db)

    def list_statements(self, company_id: int) -> list[Statement]:
        company = self.companies.get_company(company_id)
        if company is None:
            raise ValueError(f"Unknown company_id={company_id}")
        return self.statements.list_for_company(company_id)

    def get_statement(self, company_id: int, statement_id: int) -> Statement:
        statement = self.statements.get(statement_id)
        if statement is None or statement.company_id != company_id:
            raise ValueError(f"Statement {statement_id} not found for company {company_id}")
        return statement

    def patch_statement(
        self,
        company_id: int,
        statement_id: int,
        fields: dict[str, float],
        status: str | None = "accepted",
    ) -> Statement:
        statement = self.get_statement(company_id, statement_id)
        return self.statements.update_fields(
            statement,
            fields=fields,
            status=status or "accepted",
            clear_issues=True,
        )

    @staticmethod
    def serialize(statement: Statement) -> dict:
        payload = json.loads(statement.payload_json)
        issues = json.loads(statement.issues_json or "[]")
        return {
            "id": statement.id,
            "company_id": statement.company_id,
            "upload_id": statement.upload_id,
            "period": statement.period,
            "statement_type": statement.statement_type,
            "status": statement.status,
            "confidence": statement.confidence,
            "fields": payload.get("fields", {}),
            "field_confidence": payload.get("field_confidence", {}),
            "issues": issues,
            "created_at": statement.created_at,
            "updated_at": statement.updated_at,
        }
