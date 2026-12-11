

import ollama

def generate_answer(prompt):

    response = ollama.generate(
        model="llama3.2:1b",
        prompt=prompt
    )

    return response["response"]


if __name__ == "__main__":

    question = input("Ask AI: ")

    answer = generate_answer(question)

    print("\nAI Answer:")
    print(answer)
