
# embeddings.py
# Day 4: Embedding generation (all-MiniLM-L6-v2)

from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    """Convert text chunks into numerical vectors."""

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":
    from pdf_loader import load_pdf
    from text_splitter import split_text

    pdf_path = "data/pdfs/uploads/Smart_Farming_Roleplay_Report.pdf"

    text = load_pdf(pdf_path)
    chunks = split_text(text)

    embeddings = generate_embeddings(chunks)

    print("\nEmbedding Generation Successful!")
    print("Total Chunks:", len(chunks))
    print("Embedding Shape:", embeddings.shape)
    print("First Embedding:", embeddings[0][:10])
