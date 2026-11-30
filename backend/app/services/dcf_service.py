"""DCF orchestration service."""

from __future__ import annotations

from backend.app.api.schemas.dcf import DCFAssumptionsRequest, DCFResultResponse
from backend.app.engines.dcf_engine.valuation import dcf_value, project_fcf


class DCFService:
    def run(self, company_id: int, assumptions: DCFAssumptionsRequest) -> DCFResultResponse:
        if assumptions.base_fcf is None:
            raise ValueError("base_fcf is required for DCF in the MVP skeleton")
        projected = project_fcf(assumptions.base_fcf, assumptions.revenue_growth)
        result = dcf_value(
            projected_fcf=projected,
            wacc=assumptions.wacc,
            terminal_growth=assumptions.terminal_growth,
            net_debt=assumptions.net_debt,
            shares_outstanding=assumptions.shares_outstanding,
        )
        return DCFResultResponse(
            company_id=company_id,
            enterprise_value=result.enterprise_value,
            equity_value=result.equity_value,
            implied_value_per_share=result.implied_value_per_share,
            projected_fcf=result.projected_fcf,
            assumptions=assumptions,
        )
