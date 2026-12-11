
# rag_pipeline.py
# DocuMind AI - Complete RAG Pipeline

from retriever import retrieve_documents
from llm import generate_answer


def get_context(question):

    documents = retrieve_documents(question)

    if not documents:
        return ""

    return "\n\n".join(
        doc["text"] for doc in documents
    )


def create_prompt(question, context):

    return f"""
You are DocuMind AI, an intelligent document assistant.

Answer the question clearly in simple English.

Rules:
- Use only the PDF context.
- Explain the answer meaningfully.
- Do not invent information.
- If unavailable, say:
"The answer is not available in the uploaded PDF."

PDF Context:
{context}

Question:
{question}

Answer:
"""


def ask_question(question):

    if not question.strip():
        return "Please enter a question."

    context = get_context(question)

    if not context:
        return "No relevant information found in the uploaded PDF."

    prompt = create_prompt(question, context)

    return generate_answer(prompt).strip()


if __name__ == "__main__":

    print("DOCUMIND AI")

    while True:

        question = input("\nAsk a question (type exit to stop): ")

        if question.lower().strip() == "exit":
            break

        print("\nAI Answer:")
        print(ask_question(question))
