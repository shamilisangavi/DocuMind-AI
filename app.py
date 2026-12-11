
# app.py
# DocuMind AI - PDF Upload + RAG Chatbot

import streamlit as st
import hashlib
from pathlib import Path

from pdf_loader import load_pdf
from text_splitter import split_text
from embeddings import generate_embeddings
from vector_store import create_vector_store, save_vector_store
from rag_pipeline import ask_question


st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #100d1c;
    color: white;
}
.main-title {
    font-size: 38px;
    font-weight: bold;
    color: #b794ff;
}
.subtitle {
    color: #c4b5fd;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">📚 DocuMind AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Intelligent Document Question & Answer Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    st.success("AI Model: Llama 3.2 1B")
    st.info("Vector Database: FAISS")
    st.info("Embeddings: all-MiniLM-L6-v2")

    uploaded_file = st.file_uploader(
        "📄 Upload your PDF",
        type=["pdf"]
    )

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_hash" not in st.session_state:
    st.session_state.document_hash = None

if "document_ready" not in st.session_state:
    st.session_state.document_ready = False

# Process uploaded PDF
if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()
    file_hash = hashlib.sha256(pdf_bytes).hexdigest()

    if file_hash != st.session_state.document_hash:

        with st.spinner("Processing your PDF... Please wait"):

            try:
                upload_dir = Path("data/pdfs/uploads")
                upload_dir.mkdir(parents=True, exist_ok=True)

                pdf_path = upload_dir / "uploaded_document.pdf"
                pdf_path.write_bytes(pdf_bytes)

                # Extract text
                text = load_pdf(str(pdf_path))

                if not text.strip():
                    raise ValueError(
                        "No readable text found in this PDF."
                    )

                # Split text
                chunks = split_text(text)

                if not chunks:
                    raise ValueError("No text chunks generated.")

                # Generate embeddings
                embeddings = generate_embeddings(chunks)

                # Create FAISS database
                index = create_vector_store(embeddings)

                # Save database
                save_vector_store(index, chunks)

                st.session_state.document_hash = file_hash
                st.session_state.document_ready = True
                st.session_state.messages = []

                st.success("PDF processed successfully!")

            except Exception as error:
                st.session_state.document_ready = False
                st.error(f"PDF processing failed: {error}")

    if st.session_state.document_ready:
        st.success(f"📄 Active document: {uploaded_file.name}")

else:
    st.info("👈 Upload a PDF using the sidebar to start.")

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Welcome message
if not st.session_state.messages:
    st.markdown("### 👋 Welcome to DocuMind AI!")
    st.write("Upload a PDF and ask questions about its contents.")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if st.session_state.document_ready:

    question = st.chat_input("Ask something about your PDF...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching document and generating answer..."):

                try:
                    answer = ask_question(question)
                except Exception as error:
                    answer = f"Error: {error}"

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
