

from retriever import retrieve_documents
from llm import generate_answer


def ask_question(question):

    documents = retrieve_documents(question)

    if not documents:
        return "No relevant information found in the uploaded PDF."

    context = "\n\n".join(
        [doc["text"] for doc in documents]
    )

    prompt = f"""
Answer the question using ONLY the context below.
Do not make up information.

If the answer is unavailable, say:
"The answer is not available in the uploaded PDF."

Context:
{context}

Question:
{question}

Answer:
"""

    return generate_answer(prompt)


if __name__ == "__main__":

    print("========== DOCUMIND AI ==========")

    while True:

        question = input("\nAsk a question (type exit to stop): ")

        if question.lower().strip() == "exit":
            break

        answer = ask_question(question)

        print("\nAI Answer:")
        print(answer)
