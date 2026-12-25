from pathlib import Path

import streamlit as st

st.set_page_config(page_title="AI Game Development with Unity | PixelForge", layout="wide", initial_sidebar_state="collapsed")

# Keep the course inside a viewport-sized frame so its header and dialogs stay in view.
st.html("""
<style>
  .stApp { background-color: #090b0e; }
  .stMainBlockContainer { padding: 3.75rem 0 0; max-width: none; }
  [data-testid="stHeader"] { background-color: #090b0e; }
  [data-testid="stIFrame"] iframe, iframe[data-testid="stIFrame"],
  [data-testid="stIframe"] iframe, iframe[data-testid="stIframe"] {
    height: calc(100dvh - 3.75rem) !important; display: block; border: 0;
  }
</style>
""")
st.iframe(Path(__file__).resolve().with_name("index.html"), width="stretch", height="stretch")
