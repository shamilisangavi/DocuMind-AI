
# retriever.py
# Day 6: Semantic Search and Document Retrieval

import faiss
import numpy as np

from embeddings import generate_embeddings
from vector_store import load_vector_store


def retrieve_documents(question, top_k=3):
    """Retrieve the most relevant PDF chunks using FAISS."""

    # Validate question
    if not question or not question.strip():
        return []

    if top_k <= 0:
        return []

    # Load FAISS database
    index, chunks = load_vector_store()

    if index.ntotal == 0 or not chunks:
        return []

    # Convert question into embedding
    question_embedding = generate_embeddings([question])

    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    # Normalize embedding for cosine similarity
    faiss.normalize_L2(question_embedding)

    # Search relevant chunks
    k = min(top_k, index.ntotal)

    scores, indices = index.search(question_embedding, k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1:
            results.append({
                "text": chunks[idx],
                "score": float(score)
            })

    return results


if __name__ == "__main__":

    print("DocuMind AI - Semantic Search")

    question = input("\nAsk a question about your PDF: ")

    results = retrieve_documents(question)

    if results:

        print("\nRelevant Content:")

        for i, result in enumerate(results, start=1):

            print(f"\n--- Result {i} ---")
            print("Similarity Score:", round(result["score"], 4))
            print("Content:", result["text"])

    else:
        print("\nNo relevant documents found.")
