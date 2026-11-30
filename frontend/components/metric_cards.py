"""Metric card helpers for Streamlit pages."""

from __future__ import annotations

import streamlit as st


def render_ratio_cards(ratios: list[dict]) -> None:
    if not ratios:
        st.write("No ratios available yet.")
        return
    cols = st.columns(min(4, len(ratios)))
    for index, item in enumerate(ratios):
        with cols[index % len(cols)]:
            value = item.get("value")
            st.metric(item.get("name", "metric"), "n/a" if value is None else f"{value:.2%}" if abs(value) <= 5 else f"{value:.2f}")
