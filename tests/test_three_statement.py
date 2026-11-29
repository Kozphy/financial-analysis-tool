from dataclasses import replace
import pytest
from financial_analysis_tool.three_statement import Balance, Assumptions, project_period

OPEN = Balance(30, 20, 10, 100, 15, 45, 100)
A = Assumptions(200, 140, 10, 5, .2, 15, 25, 12, 17, -5, 4)

def test_linked_statements():
    r = project_period(OPEN, A)
    assert r.ebit == 50
    assert r.tax == 9
    assert r.net_income == 36
    assert r.cfo == 41
    assert r.cfi == -15
    assert r.cff == -9
    assert r.closing.cash == 47
    assert r.closing.equity == 132
    assert r.closing.assets == 189
    assert r.fcff == 30
    r.closing.validate()

def test_second_period_rollforward():
    first = project_period(OPEN, A)
    second = project_period(first.closing, A)
    assert second.closing.cash == 69
    assert second.closing.debt == 35
    second.closing.validate()

@pytest.mark.parametrize("opening,a", [
    (replace(OPEN, equity=99), A),
    (OPEN, replace(A, debt_change=-50)),
    (OPEN, replace(A, dividends=1000)),
    (OPEN, replace(A, tax_rate=1.1)),
    (OPEN, replace(A, revenue=float("nan"))),
])
def test_reject_invalid(opening, a):
    with pytest.raises(ValueError):
        project_period(opening, a)

def test_loss_no_immediate_tax_benefit():
    r = project_period(OPEN, replace(A, revenue=140, debt_change=20))
    assert r.tax == 0
    assert r.fcff == -20
