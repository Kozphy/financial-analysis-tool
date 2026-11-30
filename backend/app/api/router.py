"""Aggregate API router."""

from __future__ import annotations

from fastapi import APIRouter

from backend.app.api.routes import analysis, companies, dcf, health, reports, statements, uploads

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(uploads.router)
api_router.include_router(companies.router)
api_router.include_router(statements.router)
api_router.include_router(analysis.router)
api_router.include_router(dcf.router)
api_router.include_router(reports.router)
