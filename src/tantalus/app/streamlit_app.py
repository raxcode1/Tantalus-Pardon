"""Streamlit entry point.

Run with:  uv run streamlit run src/tantalus/app/streamlit_app.py
"""

import streamlit as st

from tantalus import __version__

HEALTH_DISCLAIMER = (
    "**Health disclaimer.** Tantalus-Pardon is a budgeting and resource-management tool. "
    "It uses general, population-level dietary guidance (e.g. WHO) as constraints on cost "
    "optimization. It is **not** medical or dietetic advice and does not account for "
    "allergies, medical conditions, pregnancy, medication, children's needs or any "
    "individual requirement. Consult a qualified health professional for personal "
    "dietary decisions."
)

st.set_page_config(page_title="Tantalus-Pardon", layout="wide")
st.title("Tantalus-Pardon")
st.caption(f"Validation prototype · v{__version__}")
st.warning(HEALTH_DISCLAIMER)
st.info(
    "Scaffolding only (Week 0). Data entry, the optimizer and analytics arrive in "
    "Weeks 1 to 4 of the delivery plan (README §11)."
)
