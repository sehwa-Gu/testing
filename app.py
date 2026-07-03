import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="SE Study",
    layout="wide"
)

html = Path("index.html").read_text(encoding="utf-8")

st.components.v1.html(
    html,
    height=8000,
    scrolling=True
)