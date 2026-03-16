"""
Streamlit web app for uploading TXT files into the knowledge base.

Install Streamlit with:
    pip install streamlit

Note:
    Streamlit reruns the script whenever the page state changes.
"""
import time

import streamlit as st
from knowledge_base import KnowledgeBaseService

st.set_page_config(
    page_title="Knowledge Base Uploader",
    page_icon="📚",
    layout="centered",
)

# Lightweight custom styling to make the page look cleaner and more polished.
st.markdown(
    """
    <style>
        .main {
            padding-top: 1.5rem;
        }
        .hero-box {
            padding: 1.4rem 1.3rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #eef4ff 0%, #f8fbff 100%);
            border: 1px solid rgba(49, 51, 63, 0.08);
            margin-bottom: 1rem;
        }
        .info-card {
            padding: 1rem 1.1rem;
            border-radius: 14px;
            background: #ffffff;
            border: 1px solid rgba(49, 51, 63, 0.08);
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
            margin-top: 0.75rem;
            margin-bottom: 0.75rem;
        }
        .small-muted {
            color: #5f6b7a;
            font-size: 0.95rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-box">
        <h1 style="margin-bottom:0.35rem;">📚 Knowledge Base Upload Service</h1>
        <p class="small-muted" style="margin-bottom:0;">
            Upload a TXT file to split, embed, and store its content in the vector database.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

uploader_file = st.file_uploader(
    "Upload a TXT file",
    type=['txt'],
    accept_multiple_files=False,    # False means only one file can be uploaded at a time.
)

# session_state behaves like a dictionary and keeps objects across reruns.
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    # Extract basic file information for display.
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024    # File size in KB.

    st.markdown(
        f"""
        <div class="info-card">
            <h3 style="margin-top:0; margin-bottom:0.8rem;">File Details</h3>
            <p style="margin:0.25rem 0;"><strong>Name:</strong> {file_name}</p>
            <p style="margin:0.25rem 0;"><strong>Type:</strong> {file_type}</p>
            <p style="margin:0.25rem 0;"><strong>Size:</strong> {file_size:.2f} KB</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # getvalue() -> bytes -> decode('utf-8')
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("Indexing the file into the knowledge base..."):  # Show a loading spinner while processing.
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)

    if result.startswith("[Success]"):
        st.success(result)
    elif result.startswith("[Skipped]"):
        st.warning(result)
    else:
        st.info(result)
