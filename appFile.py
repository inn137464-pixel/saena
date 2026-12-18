import streamlit as st

from app_file import render
from editor import edit_panel


if __name__ == "__main__":
    st.title("AI 기사 편집기 · 파일")
    render()
    st.divider()
    edit_panel()
