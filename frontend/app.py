"""Streamlit entrypoint for Financial Analysis Platform."""

from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Financial Analysis Platform",
    page_icon="📊",
    layout="wide",
)

st.title("Financial Analysis Platform")
st.caption("Bloomberg Lite + AI Financial Analyst workspace (skeleton)")

st.markdown(
    """
Use the sidebar pages to navigate the analyst workflow:

1. **Upload Workspace** — ingest financial statements
2. **Company Analysis** — ratios and trends
3. **Risk & Valuation** — risk signals and DCF
4. **AI Analyst Report** — draft investment memo
"""
)

st.info("This frontend is a skeleton aligned to PRD.md and ARCHITECTURE.md. Wire live API calls as backend endpoints mature.")
