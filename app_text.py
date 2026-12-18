import streamlit as st

from editor import draft_panel


def render():
    source = st.text_area("보도자료·인터뷰·취재 메모", height=220)
    draft_panel(source, "text")
