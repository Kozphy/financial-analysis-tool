"""Ratio, trend, and risk endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Body

from backend.app.api.schemas import RatioResponse, RiskSignalResponse, TrendResponse
from backend.app.api.schemas.ratios import RatioItem
from backend.app.api.schemas.trends import TrendPoint as TrendPointSchema
from backend.app.services.analysis_service import AnalysisService

router = APIRouter(tags=["analysis"])
service = AnalysisService()


@router.post("/companies/{company_id}/ratios", response_model=RatioResponse)
def compute_ratios(company_id: int, fields: dict[str, float] = Body(...)) -> RatioResponse:
    ratios = service.compute_ratios(fields)
    return RatioResponse(
        company_id=company_id,
        ratios=[
            RatioItem(name=item.name, value=item.value, formula=item.formula, source_fields=item.source_fields)
            for item in ratios
        ],
    )


@router.post("/companies/{company_id}/trends", response_model=TrendResponse)
def compute_trends(
    company_id: int,
    series: list[dict[str, float | str | None]] = Body(...),
) -> TrendResponse:
    tuples = [(str(row["period"]), str(row["metric"]), row.get("value")) for row in series]
    points, summary = service.compute_trends(tuples)
    return TrendResponse(
        company_id=company_id,
        points=[
            TrendPointSchema(period=p.period, metric=p.metric, value=p.value, change_pct=p.change_pct)
            for p in points
        ],
        summary=summary,
    )


@router.post("/companies/{company_id}/risks", response_model=list[RiskSignalResponse])
def compute_risks(company_id: int, fields: dict[str, float] = Body(...)) -> list[RiskSignalResponse]:
    signals = service.compute_risks(fields)
    return [
        RiskSignalResponse(
            company_id=company_id,
            period="latest",
            signal_type=signal.signal_type,
            severity=signal.severity,
            reason=signal.reason,
            metric_value=signal.metric_value,
            recommendation=signal.recommendation,
        )
        for signal in signals
    ]
