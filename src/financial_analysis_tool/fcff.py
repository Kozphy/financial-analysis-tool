"""Explicit unlevered cash flow inputs for WACC-based valuation."""
from dataclasses import dataclass
from math import isfinite
from typing import Iterable

from .valuation import DCFResult, dcf_valuation


@dataclass(frozen=True)
class OperatingCashFlow:
    ebit: float
    tax_rate: float
    depreciation_amortization: float
    capital_expenditures: float
    change_operating_nwc: float

    def fcff(self) -> float:
        values = (self.ebit, self.tax_rate, self.depreciation_amortization,
                  self.capital_expenditures, self.change_operating_nwc)
        if not all(isfinite(v) for v in values):
            raise ValueError("FCFF inputs must be finite")
        if not 0 <= self.tax_rate <= 1:
            raise ValueError("tax rate must be between zero and one")
        if self.depreciation_amortization < 0 or self.capital_expenditures < 0:
            raise ValueError("D&A and capex must be nonnegative")
        return (self.ebit * (1 - self.tax_rate)
                + self.depreciation_amortization
                - self.capital_expenditures - self.change_operating_nwc)


def assured_dcf(periods: Iterable[OperatingCashFlow], wacc: float,
                terminal_growth: float, net_debt: float = 0,
                shares: float | None = None) -> DCFResult:
    """Use explicit FCFF only; no implicit CFO-minus-capex substitution."""
    if not all(isfinite(v) for v in (wacc, terminal_growth, net_debt)):
        raise ValueError("valuation inputs must be finite")
    if wacc <= 0 or terminal_growth <= -1 or wacc <= terminal_growth:
        raise ValueError("invalid WACC or terminal growth")
    if shares is not None and (not isfinite(shares) or shares <= 0):
        raise ValueError("shares must be finite and positive")
    return dcf_valuation([p.fcff() for p in periods], wacc,
                         terminal_growth, net_debt, shares)
