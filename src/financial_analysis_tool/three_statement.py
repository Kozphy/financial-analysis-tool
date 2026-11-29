"""Simplified linked statements, with explicit financing and no cash plug."""
from dataclasses import dataclass
from math import isfinite, isclose

from .fcff import OperatingCashFlow


@dataclass(frozen=True)
class Balance:
    cash: float
    receivables: float
    inventory: float
    ppe: float
    payables: float
    debt: float
    equity: float

    @property
    def assets(self):
        return self.cash + self.receivables + self.inventory + self.ppe

    @property
    def nwc(self):
        return self.receivables + self.inventory - self.payables

    def validate(self):
        values = vars(self)
        if not all(isfinite(v) for v in values.values()):
            raise ValueError("nonfinite balance")
        if any(v < 0 for k, v in values.items() if k != "equity"):
            raise ValueError("negative asset or liability")
        if not isclose(self.assets, self.payables + self.debt + self.equity,
                       rel_tol=1e-10, abs_tol=1e-8):
            raise ValueError("unbalanced statement")


@dataclass(frozen=True)
class Assumptions:
    revenue: float
    cash_operating_costs: float
    depreciation: float
    interest: float
    tax_rate: float
    capex: float
    receivables: float
    inventory: float
    payables: float
    debt_change: float = 0
    dividends: float = 0


@dataclass(frozen=True)
class LinkedPeriod:
    ebit: float
    tax: float
    net_income: float
    cfo: float
    cfi: float
    cff: float
    closing: Balance
    fcff: float


def project_period(opening: Balance, a: Assumptions) -> LinkedPeriod:
    opening.validate()
    if not all(isfinite(v) for v in vars(a).values()):
        raise ValueError("nonfinite assumptions")
    if any(v < 0 for k, v in vars(a).items() if k != "debt_change"):
        raise ValueError("negative operating assumption")
    if a.tax_rate > 1:
        raise ValueError("invalid tax rate")
    ebit = a.revenue - a.cash_operating_costs - a.depreciation
    pretax = ebit - a.interest
    tax = max(pretax, 0) * a.tax_rate
    ni = pretax - tax
    delta_nwc = a.receivables + a.inventory - a.payables - opening.nwc
    cfo = ni + a.depreciation - delta_nwc
    cfi = -a.capex
    cff = a.debt_change - a.dividends
    closing = Balance(opening.cash + cfo + cfi + cff,
                      a.receivables, a.inventory,
                      opening.ppe + a.capex - a.depreciation,
                      a.payables, opening.debt + a.debt_change,
                      opening.equity + ni - a.dividends)
    closing.validate()
    # No immediate tax benefit on operating losses; no NOL schedule.
    fcff = OperatingCashFlow(ebit, a.tax_rate if ebit > 0 else 0,
                             a.depreciation, a.capex, delta_nwc).fcff()
    return LinkedPeriod(ebit, tax, ni, cfo, cfi, cff, closing, fcff)
