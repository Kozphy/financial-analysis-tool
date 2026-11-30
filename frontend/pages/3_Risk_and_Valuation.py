"""Risk and DCF valuation workspace."""

from __future__ import annotations

import streamlit as st

from frontend.components.risk_table import render_risk_table
from frontend.services.api_client import APIClient
from frontend.state.session import get_selected_company_id

st.title("Risk & Valuation")
client = APIClient()
company_id = get_selected_company_id() or st.number_input("Company ID", min_value=1, value=1, step=1)

st.subheader("Risk signals")
fields = {
    "revenue": st.number_input("revenue", value=1000.0),
    "cost_of_revenue": st.number_input("cost_of_revenue", value=400.0),
    "operating_expenses": st.number_input("operating_expenses", value=250.0),
    "net_income": st.number_input("net_income", value=180.0),
    "current_assets": st.number_input("current_assets", value=600.0),
    "current_liabilities": st.number_input("current_liabilities", value=300.0),
    "total_assets": st.number_input("total_assets", value=2000.0),
    "total_liabilities": st.number_input("total_liabilities", value=900.0),
}
if st.button("Run risk engine"):
    try:
        signals = client.compute_risks(int(company_id), fields)
        render_risk_table(signals)
    except Exception as exc:  # noqa: BLE001
        st.error(f"Risk request failed: {exc}")

st.subheader("DCF assumptions")
assumptions = {
    "base_fcf": st.number_input("base_fcf", value=100.0),
    "wacc": st.number_input("wacc", value=0.08, format="%.4f"),
    "terminal_growth": st.number_input("terminal_growth", value=0.025, format="%.4f"),
    "net_debt": st.number_input("net_debt", value=0.0),
    "shares_outstanding": st.number_input("shares_outstanding", value=10.0),
    "revenue_growth": [0.05, 0.04, 0.03, 0.03, 0.02],
}
if st.button("Run DCF"):
    try:
        result = client.run_dcf(int(company_id), assumptions)
        st.json(result)
    except Exception as exc:  # noqa: BLE001
        st.error(f"DCF request failed: {exc}")
