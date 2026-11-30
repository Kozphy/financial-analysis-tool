"""Statement persistence helpers."""

from __future__ import annotations

import json
from sqlalchemy import select

from backend.app.engines.upload_engine.schema import NormalizedPeriod
from backend.app.models import Statement
from backend.app.models.entities import utcnow
from backend.app.repositories.base import BaseRepository


class StatementRepository(BaseRepository):
    def list_for_company(self, company_id: int) -> list[Statement]:
        stmt = (
            select(Statement)
            .where(Statement.company_id == company_id)
            .order_by(Statement.period.asc(), Statement.id.asc())
        )
        return list(self.db.scalars(stmt).all())

    def get(self, statement_id: int) -> Statement | None:
        return self.db.get(Statement, statement_id)

    def create_from_period(
        self,
        *,
        company_id: int,
        upload_id: int | None,
        period: NormalizedPeriod,
        status: str,
        period_confidence: float,
    ) -> Statement:
        statement = Statement(
            company_id=company_id,
            upload_id=upload_id,
            period=period.period,
            statement_type=period.statement_type,
            payload_json=json.dumps(
                {
                    "fields": period.fields,
                    "field_confidence": period.field_confidence,
                }
            ),
            confidence=period_confidence,
            status=status,
            issues_json=json.dumps(
                [
                    {
                        "field": issue.field,
                        "severity": issue.severity,
                        "message": issue.message,
                        "period": issue.period,
                    }
                    for issue in period.issues
                ]
            ),
        )
        self.db.add(statement)
        self.db.commit()
        self.db.refresh(statement)
        return statement

    def update_fields(
        self,
        statement: Statement,
        *,
        fields: dict[str, float],
        field_confidence: dict[str, float] | None = None,
        status: str | None = None,
        clear_issues: bool = False,
    ) -> Statement:
        payload = json.loads(statement.payload_json)
        payload["fields"] = fields
        if field_confidence is not None:
            payload["field_confidence"] = field_confidence
        else:
            # Manual corrections are treated as high confidence.
            payload["field_confidence"] = {key: 1.0 for key in fields}
        statement.payload_json = json.dumps(payload)
        statement.confidence = 1.0
        if status is not None:
            statement.status = status
        if clear_issues:
            statement.issues_json = json.dumps([])
        statement.updated_at = utcnow()
        self.db.add(statement)
        self.db.commit()
        self.db.refresh(statement)
        return statement
