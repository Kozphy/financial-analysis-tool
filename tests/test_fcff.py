import pytest

from financial_analysis_tool.fcff import OperatingCashFlow, assured_dcf


def test_fcff_bridge():
    assert OperatingCashFlow(100, .25, 10, 20, 5).fcff() == 60
    assert OperatingCashFlow(100, .25, 10, 20, -5).fcff() == 70


@pytest.mark.parametrize("tax,da,capex,nwc", [
    (-.1, 10, 20, 5), (1.1, 10, 20, 5), (.25, -1, 20, 5),
    (.25, 10, -1, 5), (.25, 10, 20, float("nan")),
])
def test_invalid_fcff(tax, da, capex, nwc):
    with pytest.raises(ValueError):
        OperatingCashFlow(100, tax, da, capex, nwc).fcff()


def test_dcf_independent_closed_form():
    p = OperatingCashFlow(100, .25, 10, 20, 5)
    result = assured_dcf([p], .1, .02, 10, 5)
    expected_ev = (60 + 60 * 1.02 / .08) / 1.1
    assert result.enterprise_value == pytest.approx(expected_ev)
    assert result.implied_value_per_share == pytest.approx((expected_ev - 10) / 5)


@pytest.mark.parametrize("wacc,growth", [(0, 0), (.1, .1), (float("nan"), .02)])
def test_invalid_discount(wacc, growth):
    with pytest.raises(ValueError):
        assured_dcf([OperatingCashFlow(100, .25, 10, 20, 5)], wacc, growth)
