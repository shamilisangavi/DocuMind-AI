
import streamlit as st
import hashlib
import html
from pathlib import Path

from pdf_loader import load_pdf
from text_splitter import split_text
from embeddings import generate_embeddings
from vector_store import create_vector_store, save_vector_store
from rag_pipeline import ask_question


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. PROFESSIONAL DARK UI
# =========================================================

st.markdown("""
<style>

/* ================ GLOBAL ================ */

.stApp {
    background: #0b1120 !important;
    color: #f8fafc !important;
}

html, body {
    background: #0b1120 !important;
}

.block-container {
    max-width: 1280px;
    padding-top: 2rem;
    padding-bottom: 7rem;
}

header[data-testid="stHeader"] {
    background: #0b1120 !important;
}

[data-testid="stToolbar"] {
    background: #0b1120 !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* ================ GENERAL TEXT ================ */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp label {
    color: #f8fafc;
}

.stApp [data-testid="stMarkdownContainer"] {
    color: #f8fafc;
}

/* ================ SIDEBAR ================ */

section[data-testid="stSidebar"] {
    background: #101a30 !important;
    border-right: 1px solid #293957 !important;
}

section[data-testid="stSidebar"] > div {
    padding: 1.4rem 1rem 2rem;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #c4b5fd !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #f8fafc !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #293957 !important;
}

/* ================ SETTINGS CARDS ================ */

.setting-card {
    background: linear-gradient(135deg, #29245f, #312e81);
    border: 1px solid #6258c9;
    border-radius: 13px;
    padding: 15px;
    margin: 12px 0;
    color: #ffffff !important;
    font-size: 13px;
    font-weight: 600;
    line-height: 1.8;
}

/* ================ PDF UPLOADER ================ */

div[data-testid="stFileUploader"] {
    background: #211d52 !important;
    border: 1px solid #7669e8 !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

div[data-testid="stFileUploaderDropzone"] {
    background: #171f38 !important;
    border: 1px dashed #a78bfa !important;
    border-radius: 11px !important;
}

div[data-testid="stFileUploaderDropzone"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}

div[data-testid="stFileUploader"] button {
    background: linear-gradient(135deg, #7c3aed, #5b4bdb) !important;
    color: #ffffff !important;
    border: 1px solid #a78bfa !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
}

div[data-testid="stFileUploader"] button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* ================ LOGO ================ */

.brand-mark {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 54px;
    height: 54px;
    border-radius: 15px;
    background: linear-gradient(135deg, #8b5cf6, #4f46e5);
    color: #ffffff !important;
    font-size: 21px;
    font-weight: 800;
}

/* ================ HEADER ================ */

.brand-subtitle {
    color: #a5b4fc !important;
    font-size: 14px;
}

/* ================ CONTENT CARDS ================ */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #151f38 !important;
    border: 1px solid #344467 !important;
    border-radius: 15px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] p {
    color: #f8fafc !important;
}

/* ================ CUSTOM SUCCESS MESSAGE ================ */

.custom-success {
    background: #17243b !important;
    border: 1px solid #22c55e !important;
    border-radius: 12px;
    padding: 15px 18px;
    margin: 12px 0;
    color: #ffffff !important;
    font-size: 14px;
    font-weight: 600;
    overflow-wrap: anywhere;
}

.custom-success * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* ================ CUSTOM ERROR MESSAGE ================ */

.custom-error {
    background: #17243b !important;
    border: 1px solid #ef4444 !important;
    border-radius: 12px;
    padding: 15px 18px;
    margin: 12px 0;
    color: #ffffff !important;
    font-size: 14px;
    font-weight: 600;
    overflow-wrap: anywhere;
}

.custom-error * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* ================ CUSTOM INFO MESSAGE ================ */

.custom-info {
    background: #17243b !important;
    border: 1px solid #6366f1 !important;
    border-radius: 12px;
    padding: 15px 18px;
    margin: 12px 0;
    color: #ffffff !important;
    font-size: 14px;
}

/* ================ BUTTONS ================ */

.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: #ffffff !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 10px !important;
    font-weight: 650 !important;
    min-height: 42px;
}

.stButton > button:hover {
    background: #5b21b6 !important;
    border-color: #c4b5fd !important;
    color: #ffffff !important;
}

/* ================ CHAT MESSAGES ================ */

div[data-testid="stChatMessage"] {
    background: #151f38 !important;
    border: 1px solid #344467 !important;
    border-radius: 14px !important;
    padding: 16px !important;
    margin-bottom: 14px !important;
}

div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] *,
div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] strong,
div[data-testid="stChatMessage"] em {
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
    opacity: 1 !important;
}

div[data-testid="stChatMessage"] ol,
div[data-testid="stChatMessage"] ul {
    color: #f8fafc !important;
    padding-left: 28px !important;
}

div[data-testid="stChatMessage"] li::marker {
    color: #c4b5fd !important;
    font-weight: bold !important;
}

/* ================ CHAT INPUT ================ */

div[data-testid="stBottom"] {
    background: #0b1120 !important;
}

div[data-testid="stBottom"] > div {
    background: #0b1120 !important;
}

div[data-testid="stChatInput"] {
    background: #151f38 !important;
    border: 1px solid #8b5cf6 !important;
    border-radius: 14px !important;
}

div[data-testid="stChatInput"] > div {
    background: #151f38 !important;
    border-radius: 14px !important;
}

div[data-testid="stChatInput"] textarea,
div[data-testid="stChatInput"] textarea:focus {
    background: #151f38 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #a78bfa !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"] button {
    background: #6d28d9 !important;
    color: #ffffff !important;
    border-radius: 9px !important;
}

div[data-testid="stChatInput"] button svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* ================ DIVIDER ================ */

hr {
    border-color: #293957 !important;
}

/* ================ RESPONSIVE ================ */

@media (max-width: 700px) {
    .block-container {
        padding: 1rem 1rem 6rem;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_hash" not in st.session_state:
    st.session_state.document_hash = None

if "document_ready" not in st.session_state:
    st.session_state.document_ready = False


# =========================================================
# 4. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## ⚙️ Settings")

    st.markdown("""
    <div class="setting-card">
        🤖 AI Model<br>
        <span style="color:#c4b5fd;">Llama 3.2 1B</span>
    </div>

    <div class="setting-card">
        🗄️ Vector Database<br>
        <span style="color:#c4b5fd;">FAISS</span>
    </div>

    <div class="setting-card">
        🧠 Embeddings<br>
        <span style="color:#c4b5fd;">all-MiniLM-L6-v2</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 📄 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose your PDF document",
        type=["pdf"],
        key="pdf_uploader"
    )

    st.caption("Maximum file size: 200 MB • PDF only")


# =========================================================
# 5. MAIN HEADER
# =========================================================

header_col1, header_col2 = st.columns([0.10, 0.90])

with header_col1:
    st.markdown(
        '<div class="brand-mark">DM</div>',
        unsafe_allow_html=True
    )

with header_col2:
    st.markdown("# DocuMind AI")
    st.markdown(
        '<div class="brand-subtitle">'
        'Intelligent Document Question & Answer Assistant'
        '</div>',
        unsafe_allow_html=True
    )

st.divider()


# =========================================================
# 6. PDF PROCESSING
# =========================================================

if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()
    file_hash = hashlib.sha256(pdf_bytes).hexdigest()

    if file_hash != st.session_state.document_hash:

        st.session_state.document_ready = False

        with st.spinner("Processing your PDF... Please wait"):

            try:

                upload_dir = Path("data/pdfs/uploads")
                upload_dir.mkdir(parents=True, exist_ok=True)

                pdf_path = upload_dir / "uploaded_document.pdf"
                pdf_path.write_bytes(pdf_bytes)

                text = load_pdf(str(pdf_path))

                if not text or not text.strip():
                    raise ValueError(
                        "No readable text found in this PDF."
                    )

                chunks = split_text(text)

                if not chunks:
                    raise ValueError(
                        "No text chunks generated."
                    )

                embeddings = generate_embeddings(chunks)

                index = create_vector_store(embeddings)

                save_vector_store(index, chunks)

                st.session_state.document_hash = file_hash
                st.session_state.document_ready = True
                st.session_state.messages = []

            except Exception as error:

                st.session_state.document_ready = False

                error_message = html.escape(str(error))

                st.markdown(
                    f'<div class="custom-error">'
                    f'⚠️ PDF processing failed: {error_message}'
                    f'</div>',
                    unsafe_allow_html=True
                )

    if st.session_state.document_ready:

        safe_filename = html.escape(uploaded_file.name)

        st.markdown(
            f'<div class="custom-success">'
            f'✓ Document ready: {safe_filename}'
            f'</div>',
            unsafe_allow_html=True
        )


# =========================================================
# 7. WELCOME SECTION
# =========================================================

if not st.session_state.document_ready:

    with st.container(border=True):

        st.caption("YOUR AI DOCUMENT ASSISTANT")

        st.title("👋 Welcome to DocuMind AI")

        st.write(
            "Turn your documents into knowledge. "
            "Upload a PDF, ask questions, and get intelligent "
            "answers based on your document content."
        )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 📄 Upload PDF")
            st.caption("Upload your PDF document securely.")

    with col2:
        with st.container(border=True):
            st.markdown("### 🔍 Smart Search")
            st.caption("Find relevant information using AI.")

    with col3:
        with st.container(border=True):
            st.markdown("### 💬 Ask Questions")
            st.caption("Get answers from your document.")

    with st.container(border=True):

        st.markdown("📌 **Getting Started**")

        st.write(
            "Upload and process a PDF from the left sidebar "
            "to start asking questions."
        )


# =========================================================
# 8. CLEAR CHAT
# =========================================================

if st.session_state.document_ready:

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()


# =========================================================
# 9. CHAT HISTORY
# =========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =========================================================
# 10. CHAT INPUT AND AI RESPONSE
# =========================================================

if st.session_state.document_ready:

    question = st.chat_input(
        "Ask anything about your uploaded PDF..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Searching document and generating answer..."
            ):

                try:

                    answer = ask_question(question)

                    if answer is None or not str(answer).strip():
                        answer = (
                            "I could not generate an answer. "
                            "Please try again."
                        )

                except Exception as error:

                    answer = f"Error: {error}"

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

else:

    st.markdown(
        '<div class="custom-info">'
        '⚠️ Upload and process a PDF before asking questions.'
        '</div>',
        unsafe_allow_html=True
    )
