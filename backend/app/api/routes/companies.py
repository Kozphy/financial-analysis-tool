"""Company endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.schemas import CompanyCreateRequest, CompanyResponse
from backend.app.db.session import get_db
from backend.app.repositories.company_repository import CompanyRepository

router = APIRouter(prefix="/companies", tags=["companies"])


@router.get("", response_model=list[CompanyResponse])
def list_companies(db: Session = Depends(get_db)) -> list[CompanyResponse]:
    return [CompanyResponse.model_validate(item) for item in CompanyRepository(db).list_companies()]


@router.post("", response_model=CompanyResponse)
def create_company(payload: CompanyCreateRequest, db: Session = Depends(get_db)) -> CompanyResponse:
    repo = CompanyRepository(db)
    existing = repo.get_by_name(payload.name)
    if existing is not None:
        raise HTTPException(status_code=409, detail="Company already exists")
    company = repo.create(name=payload.name, ticker=payload.ticker)
    return CompanyResponse.model_validate(company)


@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(company_id: int, db: Session = Depends(get_db)) -> CompanyResponse:
    company = CompanyRepository(db).get_company(company_id)
    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return CompanyResponse.model_validate(company)
