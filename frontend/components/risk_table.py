"""Risk signal table component."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_risk_table(signals: list[dict]) -> None:
    if not signals:
        st.success("No rule-based risk signals detected.")
        return
    st.dataframe(pd.DataFrame(signals), use_container_width=True)
