import streamlit as st
import PyPDF2

st.set_page_config(page_title="PDF Keyword Search", page_icon="📄")
st.title("🔍 PDF Keyword Search Tool")

uploaded_files = st.file_uploader("Upload multiple PDF files", type="pdf", accept_multiple_files=True)

search_query = st.text_input("Enter a keyword to search:")

if uploaded_files and search_query:
    for file in uploaded_files:
        st.markdown(f"---\n### 📄 File: `{file.name}`")
        reader = PyPDF2.PdfReader(file)
        found = False
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and search_query.lower() in text.lower():
                found = True
                st.markdown(f"✅ **Page {i + 1}** contains the keyword:")
                st.code(text.strip()[:500])
        if not found:
            st.warning(f"❌ Keyword not found in `{file.name}`.")

