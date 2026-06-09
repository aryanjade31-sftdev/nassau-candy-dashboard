"""
Nassau Candy — Smart Factory Recommendation System
Streamlit deployment wrapper
Run locally:   streamlit run app.py
Deploy free:   https://share.streamlit.io
"""
import streamlit as st, pathlib

st.set_page_config(
    page_title="Nassau Candy — Smart Factory System",
    page_icon="🍫", layout="wide",
    initial_sidebar_state="collapsed"
)
st.markdown("""
<style>
  #MainMenu,footer,header{visibility:hidden}
  .block-container{padding:0!important;max-width:100%!important}
  iframe{border:none!important}
</style>""", unsafe_allow_html=True)

html_file = pathlib.Path(__file__).parent / "nassau_smart_factory_dashboard.html"
if html_file.exists():
    st.components.v1.html(html_file.read_text(encoding="utf-8"), height=1100, scrolling=True)
else:
    st.error("Dashboard HTML not found. Place nassau_smart_factory_dashboard.html in the same folder.")