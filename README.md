# DocuMind AI – Intelligent Document Q&A Assistant

An AI-powered document question-answering application built using Retrieval-Augmented Generation (RAG).

## Project Overview

DocuMind AI allows users to upload PDF documents and ask questions about their contents. It retrieves relevant information using semantic search and generates context-aware answers using a locally running Large Language Model.

## Technologies Used

- Python
- Streamlit
- PyPDF2
- Sentence Transformers (all-MiniLM-L6-v2)
- FAISS Vector Database
- Ollama (Llama 3.2)
- Retrieval-Augmented Generation (RAG)

## Key Features

- PDF document upload
- Text extraction and preprocessing
- Intelligent text chunking
- Semantic search using embeddings
- FAISS-based vector retrieval
- AI-powered question answering
- Local LLM integration
- Context-based responses to reduce hallucinations

## Project Structure

```text
DocuMind-AI/
├── app.py
├── pdf_loader.py
├── text_splitter.py
├── embeddings.py
├── vector_store.py
├── retriever.py
├── llm.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
└── data/
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/shamilisangavi/DocuMind-AI.git
cd DocuMind-AI
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install Ollama and pull the model:

```bash
ollama pull llama3.2:1b
```

5. Start the application:

```bash
streamlit run app.py
```

## How It Works

1. Upload a PDF document.
2. Extract and preprocess its text.
3. Split the text into smaller chunks.
4. Generate vector embeddings.
5. Store embeddings in FAISS.
6. Retrieve relevant chunks based on the user's question.
7. Generate an answer using Ollama.

## Author

Shamili V

GitHub: https://github.com/shamilisangavi

## Project Purpose

Developed as an AI/Generative AI project to demonstrate practical implementation of Retrieval-Augmented Generation and intelligent document question answering.
