from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="FraudShield AI", page_icon="🛡️", layout="wide")

# Remove Streamlit's default padding and chrome so the demo fills the page.
st.markdown(
    """
    <style>
      .block-container {padding: 0 !important; max-width: 100% !important;}
      header[data-testid="stHeader"], footer, #MainMenu {display: none !important;}
      iframe {border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1500, scrolling=True)
