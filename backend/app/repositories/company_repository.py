"""Company persistence helpers."""

from __future__ import annotations

from sqlalchemy import select

from backend.app.models import Company
from backend.app.repositories.base import BaseRepository


class CompanyRepository(BaseRepository):
    def list_companies(self) -> list[Company]:
        return list(self.db.scalars(select(Company).order_by(Company.name)).all())

    def get_company(self, company_id: int) -> Company | None:
        return self.db.get(Company, company_id)

    def get_by_name(self, name: str) -> Company | None:
        return self.db.scalar(select(Company).where(Company.name == name))

    def create(self, name: str, ticker: str | None = None) -> Company:
        company = Company(name=name, ticker=ticker)
        self.db.add(company)
        self.db.commit()
        self.db.refresh(company)
        return company
