import streamlit as st
from src.generator import enhance_text

st.set_page_config(page_title="AI OCR Text Enhancer")

st.title("📄 AI OCR Text Enhancer")

ocr_text = st.text_area(
    "Paste OCR Text",
    height=300,
    placeholder="Paste text extracted from OCR..."
)

output_style = st.selectbox(
    "Output Style",
    [
        "Correct Only",
        "Formatted Document",
        "Professional",
        "Easy to Read"
    ]
)

if st.button("Enhance Text"):

    if ocr_text:

        enhanced = enhance_text(
            ocr_text,
            output_style
        )

        st.subheader("Enhanced Text")

        st.write(enhanced)

    else:
        st.warning("Please paste OCR text.")