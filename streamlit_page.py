import os
from typing import Optional, List

import streamlit as st
import httpx

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


def inject_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main {
        background: #000000;
        color: #ffffff;
    }
    
    .stApp {
        background: #000000;
    }
    
    [data-testid="stSidebar"] {
        background: #0a0a0a;
        border-right: 1px solid #1a1a1a;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {
        color: #ffffff;
        font-size: 0.875rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 1rem;
    }
    
    .block-container {
        max-width: 900px;
        padding: 3rem 2rem;
    }
    
    .app-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        margin-bottom: 3rem;
        letter-spacing: -0.02em;
    }
    
    .stChatMessage {
        background: transparent;
        border: none;
        padding: 1.5rem 0;
        margin-bottom: 0;
    }
    
    .stChatMessage[data-testid="user-message"] {
        background: transparent;
    }
    
    .stChatMessage[data-testid="assistant-message"] {
        background: transparent;
        border-top: 1px solid #1a1a1a;
        border-bottom: 1px solid #1a1a1a;
        padding: 2rem 0;
        margin: 1rem 0;
    }
    
    .stChatMessage p {
        color: #ffffff;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    .stChatInput {
        background: transparent;
        border: 1px solid #2a2a2a;
        border-radius: 1.5rem;
        padding: 0.5rem;
    }
    
    .stChatInput input {
        background: transparent;
        color: #ffffff;
        font-size: 1rem;
    }
    
    .stChatInput input::placeholder {
        color: #666666;
    }
    
    .stButton button {
        background: #ffffff;
        color: #000000;
        border: none;
        border-radius: 0.75rem;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.2s;
        width: 100%;
    }
    
    .stButton button:hover {
        background: #e5e5e5;
    }
    
    .stSelectbox > div > div {
        background: #0a0a0a;
        border: 1px solid #2a2a2a;
        border-radius: 0.5rem;
        color: #ffffff;
    }
    
    .stCheckbox {
        color: #ffffff;
    }
    
    .stCheckbox label {
        color: #cccccc;
    }
    
    .stFileUploader {
        background: #0a0a0a;
        border: 1px solid #2a2a2a;
        border-radius: 0.75rem;
        padding: 1.5rem;
    }
    
    .stFileUploader label {
        color: #ffffff;
        font-weight: 500;
    }
    
    .stFileUploader [data-testid="stFileUploaderDropzone"] {
        border: 2px dashed #2a2a2a;
        border-radius: 0.5rem;
        background: transparent;
    }
    
    .stFileUploader [data-testid="stFileUploaderDropzone"]:hover {
        border-color: #4a4a4a;
    }
    
    .stExpander {
        background: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 0.5rem;
    }
    
    .stExpander [data-testid="stExpanderDetails"] {
        color: #cccccc;
    }
    
    .status-item {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.75rem;
        background: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .status-label {
        color: #999999;
        font-size: 0.875rem;
    }
    
    .status-value {
        color: #ffffff;
        font-weight: 500;
        font-size: 0.875rem;
    }
    
    .divider {
        height: 1px;
        background: #1a1a1a;
        margin: 1.5rem 0;
    }
    
    h1, h2, h3 {
        color: #ffffff;
    }
    
    .stSpinner > div {
        border-top-color: #ffffff;
    }
    
    [data-testid="stChatMessageContent"] {
        color: #ffffff;
    }
    
    code {
        background: #1a1a1a;
        color: #ffffff;
        padding: 0.2rem 0.4rem;
        border-radius: 0.25rem;
        font-size: 0.875rem;
    }
    
    .upload-icon {
        text-align: center;
        padding: 2rem 0;
    }
    
    .sidebar-section {
        margin-bottom: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)


def upload_document(file) -> Optional[dict]:
    url = f"{API_BASE_URL}/documents/upload"
    try:
        with httpx.Client(timeout=60.0) as client:
            files = {"file": (file.name, file.getvalue(), file.type)}
            resp = client.post(url, files=files)
        if resp.status_code != 200:
            st.error(f"Upload failed: {resp.text}")
            return None
        return resp.json()
    except Exception as e:
        st.error(f"Connection error: {str(e)}")
        return None


def get_document_status(doc_id: str) -> Optional[dict]:
    url = f"{API_BASE_URL}/documents/{doc_id}/status"
    try:
        with httpx.Client(timeout=30.0) as client:
            resp = client.get(url)
        if resp.status_code != 200:
            return None
        return resp.json()
    except Exception:
        return None


def query_backend(doc_id: str, query: str, backend: str, thinking: bool) -> Optional[dict]:
    url = f"{API_BASE_URL}/query"
    payload = {
        "doc_id": doc_id,
        "query": query,
        "backend": backend,
        "thinking": thinking,
    }
    try:
        with httpx.Client(timeout=120.0) as client:
            resp = client.post(url, json=payload)
        if resp.status_code != 200:
            st.error(f"Query failed: {resp.text}")
            return None
        return resp.json()
    except Exception as e:
        st.error(f"Connection error: {str(e)}")
        return None


UPLOAD_SVG = """
<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#666666" stroke-width="1.5">
    <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
    <polyline points="17 8 12 3 7 8"/>
    <line x1="12" y1="3" x2="12" y2="15"/>
</svg>
"""

CHECK_SVG = """
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.5">
    <polyline points="20 6 9 17 4 12"/>
</svg>
"""

CLOCK_SVG = """
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#666666" stroke-width="2">
    <circle cx="12" cy="12" r="10"/>
    <polyline points="12 6 12 12 16 14"/>
</svg>
"""

SPINNER_SVG = """
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2">
    <circle cx="12" cy="12" r="10" opacity="0.25"/>
    <path d="M12 2a10 10 0 0 1 10 10" stroke-linecap="round">
        <animateTransform attributeName="transform" type="rotate" from="0 12 12" to="360 12 12" dur="1s" repeatCount="indefinite"/>
    </path>
</svg>
"""


def main():
    st.set_page_config(
        page_title="RAG Chatbot",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    inject_custom_css()

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "doc_state" not in st.session_state:
        st.session_state.doc_state = {}

    # Sidebar
    with st.sidebar:
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.markdown("## Document")
        
        uploaded = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            label_visibility="collapsed"
        )

        if uploaded is not None:
            if st.button("Upload", use_container_width=True, type="primary"):
                with st.spinner("Processing..."):
                    resp = upload_document(uploaded)
                if resp is not None:
                    st.session_state.doc_state["doc_id"] = resp["doc_id"]
                    st.session_state.doc_state["filename"] = resp["filename"]
                    st.success("Uploaded")
                    st.rerun()

        doc_id = st.session_state.doc_state.get("doc_id")
        if doc_id:
            status = get_document_status(doc_id)
            if status:
                st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
                st.markdown("## Status")
                
                trad_icon = CHECK_SVG if status['traditional_ready'] else CLOCK_SVG
                trad_text = "Ready" if status['traditional_ready'] else "Processing"
                st.markdown(f'<div class="status-item">{trad_icon}<div><div class="status-label">Traditional RAG</div><div class="status-value">{trad_text}</div></div></div>', unsafe_allow_html=True)
                
                pi_icon = CHECK_SVG if status['pageindex_ready'] else CLOCK_SVG
                pi_text = "Ready" if status['pageindex_ready'] else "Processing"
                st.markdown(f'<div class="status-item">{pi_icon}<div><div class="status-label">PageIndex</div><div class="status-value">{pi_text}</div></div></div>', unsafe_allow_html=True)

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown("## Settings")
        
        backend = st.selectbox(
            "Backend",
            options=["traditional", "pageindex"],
            format_func=lambda x: "Traditional RAG" if x == "traditional" else "PageIndex",
            label_visibility="collapsed"
        )

        thinking = False
        if backend == "pageindex":
            thinking = st.checkbox(
                "Deep retrieval",
                value=False
            )
        
        st.markdown('</div>', unsafe_allow_html=True)

    # Main content
    doc_id = st.session_state.doc_state.get("doc_id")
    
    # Always show title
    st.markdown('<div class="app-title">RAG Chatbot</div>', unsafe_allow_html=True)
    
    if not doc_id:
        st.markdown(f'<div class="upload-icon">{UPLOAD_SVG}<p style="color: #666666; margin-top: 1rem;">Upload a document to start</p></div>', unsafe_allow_html=True)
    else:
        # Display messages
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                if msg["role"] == "assistant" and msg.get("sources"):
                    with st.expander("Sources"):
                        for idx, s in enumerate(msg["sources"], 1):
                            preview = s.get('preview', '')
                            score = s.get('score')
                            score_text = f" - Score: `{score:.4f}`" if isinstance(score, (int, float)) else ""
                            st.markdown(f"**{idx}.** {preview}{score_text}")

        query_text = st.chat_input("Ask a question")

        if query_text:
            st.session_state.messages.append({"role": "user", "content": query_text})
            
            with st.spinner(""):
                resp = query_backend(doc_id, query_text, backend, thinking)
            
            if resp is not None:
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": resp["answer"],
                    "backend": resp["backend"],
                    "sources": resp.get("sources", [])
                })
                st.rerun()


if __name__ == "__main__":
    main()
