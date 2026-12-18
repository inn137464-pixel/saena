import streamlit as st
from pypdf import PdfReader

from editor import draft_panel


def render():
    file = st.file_uploader("TXT 또는 PDF 업로드", type=["txt", "pdf"])
    if file is None:
        return

    try:
        if file.name.lower().endswith(".pdf"):
            reader = PdfReader(file)
            source = "\n".join(page.extract_text() or "" for page in reader.pages)
        else:
            source = file.getvalue().decode("utf-8-sig")
    except UnicodeDecodeError:
        st.error("TXT를 UTF-8 형식으로 다시 저장해 주세요.")
        return
    except Exception:
        st.error("PDF를 읽지 못했습니다. 파일이 손상됐거나 암호가 걸려 있는지 확인하세요.")
        return

    if not source.strip():
        st.warning("추출할 텍스트가 없습니다. 스캔 PDF는 OCR 처리 후 업로드하세요.")
        return

    st.caption(f"{file.name} · 추출한 텍스트 {len(source):,}자")
    source = st.text_area("추출한 자료", source, height=220, key=f"file_{file.file_id}")
    draft_panel(f"파일명: {file.name}\n\n{source}" if source.strip() else "", "file")
