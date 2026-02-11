from endee import Endee
from sentence_transformers import SentenceTransformer

ENDEE_URL = "http://localhost:8080/api/v1"
INDEX_NAME = "docs"

client = Endee()
client.set_base_url(ENDEE_URL)
index = client.get_index(name=INDEX_NAME)

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(question, top_k=3):
    query_vector = model.encode(question).tolist()

    results = index.query(
        vector=query_vector,
        top_k=top_k
    )

    formatted = []

    for r in results:
        formatted.append({
            "id": r["id"],
            "text": r["meta"]["text"],
            "similarity": r["similarity"]
        })

    return formatted


if __name__ == "__main__":
    question = input("Ask a question: ")
    results = retrieve(question)

    print("\nTop Results:\n")
    for r in results:
        print("ID:", r["id"])
        print("Similarity:", r["similarity"])
        print("Text:", r["text"])
        print("-" * 40)


