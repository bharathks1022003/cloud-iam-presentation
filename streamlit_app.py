from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Cloud IAM Permission Analyzer",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove default Streamlit margins so the 3D presentation fills the screen
st.markdown(
    """
    <style>
        .block-container { padding: 0 !important; max-width: 100% !important; }
        header[data-testid="stHeader"] { display: none; }
        iframe { height: 100vh !important; border: none !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

html_file = Path("index.html")
st.iframe(html_file, width="stretch", height=900)
