"""Company analysis page for ratios and trends."""

from __future__ import annotations

import streamlit as st

from frontend.components.metric_cards import render_ratio_cards
from frontend.services.api_client import APIClient
from frontend.state.session import get_selected_company_id, set_latest_ratios

st.title("Company Analysis")
st.caption("Compute ratios from normalized statement fields.")

client = APIClient()
company_id = get_selected_company_id() or st.number_input("Company ID", min_value=1, value=1, step=1)

st.subheader("Sample normalized fields")
defaults = {
    "revenue": 1000.0,
    "cost_of_revenue": 400.0,
    "operating_expenses": 250.0,
    "net_income": 180.0,
    "current_assets": 600.0,
    "current_liabilities": 300.0,
    "total_assets": 2000.0,
    "total_liabilities": 900.0,
}
fields = {key: st.number_input(key, value=value) for key, value in defaults.items()}

if st.button("Compute ratios"):
    try:
        payload = client.compute_ratios(int(company_id), fields)
        render_ratio_cards(payload.get("ratios", []))
        set_latest_ratios({item["name"]: item["value"] for item in payload.get("ratios", [])})
    except Exception as exc:  # noqa: BLE001
        st.error(f"Ratio request failed: {exc}")
