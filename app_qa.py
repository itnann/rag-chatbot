import streamlit as st
from rag import RagService
import config_data as config


st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #f8fafc 0%, #eef2ff 100%);
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1100px;
    }
    .hero-card {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid rgba(99, 102, 241, 0.16);
        border-radius: 22px;
        padding: 1.4rem 1.6rem;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
        backdrop-filter: blur(8px);
        margin-bottom: 1rem;
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 0.35rem;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #475569;
        line-height: 1.6;
    }
    .info-card {
        background: rgba(255, 255, 255, 0.75);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 18px;
        padding: 1rem 1.1rem;
        margin-top: 0.7rem;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04);
    }
    .small-label {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #6366f1;
        margin-bottom: 0.35rem;
    }
    .small-text {
        color: #334155;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "Hello! I’m your AI knowledge assistant. Ask me anything about the uploaded knowledge base.",
        }
    ]

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()


with st.sidebar:
    st.markdown("## Workspace")
    st.caption("RAG-powered Q&A interface")

    st.markdown(
        """
        <div class="info-card">
            <div class="small-label">What this app does</div>
            <div class="small-text">
                This assistant retrieves relevant context from your vector database and answers questions in a conversational format.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-card">
            <div class="small-label">Suggested prompts</div>
            <div class="small-text">
                • Summarize the key information in the knowledge base.<br>
                • What does the document say about size recommendations?<br>
                • Compare the main points related to this product.<br>
                • Answer based only on the retrieved reference materials.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-card">
            <div class="small-label">Session status</div>
            <div class="small-text">
                Current session memory is active and connected to the RAG pipeline.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Clear chat window", use_container_width=True):
        st.session_state["messages"] = [
            {
                "role": "assistant",
                "content": "Hello! I’m your AI knowledge assistant. Ask me anything about the uploaded knowledge base.",
            }
        ]
        st.rerun()


st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">AI Knowledge Assistant</div>
        <div class="hero-subtitle">
            Ask questions in natural language and get grounded answers based on the indexed knowledge base.
            This interface is designed for a clean product-style RAG demo.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**Mode**\n\nConversational Q&A")
with col2:
    st.info("**Backend**\n\nRAG + Vector Retrieval")
with col3:
    st.info("**Output**\n\nStreaming Response")

st.divider()

for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask a question about your knowledge base...")

if prompt:
    with st.chat_message("user"):
        st.write(prompt)
    st.session_state["messages"].append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking with retrieved context..."):
            response_stream = st.session_state["rag"].chain.stream(
                {"input": prompt},
                config.session_config,
            )
            response_text = st.write_stream(response_stream)

    st.session_state["messages"].append(
        {"role": "assistant", "content": response_text}
    )
