"""AI analyst report page."""

from __future__ import annotations

import streamlit as st

from frontend.services.api_client import APIClient
from frontend.state.session import get_selected_company_id

st.title("AI Analyst Report")
st.caption("Generate a grounded draft memo from structured platform outputs.")

client = APIClient()
company_id = get_selected_company_id() or st.number_input("Company ID", min_value=1, value=1, step=1)

if st.button("Generate draft report"):
    try:
        report = client.create_report(int(company_id))
        st.success(f"Created report #{report['id']}")
        st.markdown(report["content_markdown"])
    except Exception as exc:  # noqa: BLE001
        st.error(f"Report generation failed: {exc}")
