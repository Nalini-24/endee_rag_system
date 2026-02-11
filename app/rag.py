from retrieve import retrieve
from transformers import pipeline

SIMILARITY_THRESHOLD = 0.55

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small",
    max_new_tokens=150
)

def rag_answer(question):
    retrieved_chunks = retrieve(question, top_k=3)

    # Filter by similarity threshold
    filtered = [
        chunk for chunk in retrieved_chunks
        if chunk["similarity"] >= SIMILARITY_THRESHOLD
    ]

    if not filtered:
        return "I don't know"

    context = "\n\n".join(
        [chunk["text"] for chunk in filtered]
    )


    prompt = f"""
You are a factual AI assistant.

Strict Rules:
- Answer ONLY from the provided context.
- If information is missing, reply exactly: I don't know
- Do not make assumptions.
- Keep the answer concise and professional.

Context:
{context}

Question:
{question}

Answer:
"""

    result = generator(prompt)
    return result[0]["generated_text"].strip()


if __name__ == "__main__":
    question = input("Ask a question: ")
    answer = rag_answer(question)

    print("\n🧠 Answer:\n")
    print(answer)
