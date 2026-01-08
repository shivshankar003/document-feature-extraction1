import streamlit as st
from doc_parser import extract_text
from ocr_module import extract_text_with_ocr
from feature_extractor import extract_features
from llama_parser import llama_style_parse

st.set_page_config(page_title="Document Feature Extraction", layout="wide")
st.title("📄 Document Feature Extraction System")

uploaded_file = st.file_uploader(
    "Upload PDF / DOCX / Image",
    type=["pdf", "docx", "png", "jpg"]
)

if uploaded_file:
    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())

    text = extract_text(uploaded_file.name)

    if not text.strip():
        text = extract_text_with_ocr(uploaded_file.name)

    if st.button("Extract Features"):
        keywords, entities, summary = extract_features(text)
        parsed = llama_style_parse(text)

        st.subheader("📌 Summary")
        st.write(summary)

        st.subheader("🔑 Keywords")
        st.write(keywords)

        st.subheader("👤 Named Entities")
        st.write(entities)

        st.subheader("🧠 LLaMA-style Parsed Output")
        st.json(parsed)
