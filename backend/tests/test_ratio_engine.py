"""Unit tests for the ratio engine skeleton."""

from backend.app.engines.ratio_engine.calculator import calculate_ratios


def test_calculate_ratios_for_sample_fields() -> None:
    ratios = {
        item.name: item.value
        for item in calculate_ratios(
            {
                "revenue": 100.0,
                "cost_of_revenue": 40.0,
                "operating_expenses": 30.0,
                "net_income": 20.0,
                "current_assets": 50.0,
                "current_liabilities": 25.0,
                "total_assets": 200.0,
                "total_liabilities": 80.0,
            }
        )
    }
    assert ratios["gross_margin"] == 0.6
    assert ratios["operating_margin"] == 0.3
    assert ratios["net_margin"] == 0.2
    assert ratios["current_ratio"] == 2.0
    assert ratios["debt_ratio"] == 0.4
