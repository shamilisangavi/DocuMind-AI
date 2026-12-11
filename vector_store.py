import os
import json
import faiss
import numpy as np


def create_vector_store(embeddings):
    """Create a FAISS vector database."""

    embeddings = np.asarray(embeddings, dtype="float32")

    # Normalize vectors for cosine similarity
    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


def save_vector_store(index, chunks):
    """Save FAISS index and text chunks."""

    os.makedirs("data/vector_db", exist_ok=True)

    faiss.write_index(
        index,
        "data/vector_db/index.faiss"
    )

    with open("data/vector_db/chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    print("Vector database saved successfully!")


def load_vector_store():
    """Load saved FAISS database and chunks."""

    index = faiss.read_index(
        "data/vector_db/index.faiss"
    )

    with open("data/vector_db/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    return index, chunks


if __name__ == "__main__":

    from pdf_loader import load_pdf
    from text_splitter import split_text
    from embeddings import generate_embeddings

    pdf_path = "data/pdfs/uploads/Smart_Farming_Roleplay_Report.pdf"

    print("Loading PDF...")

    text = load_pdf(pdf_path)

    print("Splitting text...")

    chunks = split_text(text)

    print("Generating embeddings...")

    embeddings = generate_embeddings(chunks)

    print("Creating FAISS database...")

    index = create_vector_store(embeddings)

    save_vector_store(index, chunks)

    print("\nFAISS Vector Database Created!")
    print("Total vectors:", index.ntotal)
    print("Vector dimensions:", index.d)
