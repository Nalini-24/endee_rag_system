from endee import Endee
from sentence_transformers import SentenceTransformer
from ingest import load_and_chunk

def embed_and_store():
    client = Endee()
    client.set_base_url("http://localhost:8080/api/v1")

    index = client.get_index(name="docs")

    model = SentenceTransformer("all-MiniLM-L6-v2")
    chunks = load_and_chunk()
    embeddings = model.encode(chunks)

    vectors = []

    for i, (text, emb) in enumerate(zip(chunks, embeddings)):
        vectors.append({
            "id": str(i),
            "vector": emb.tolist(),
            "meta": {"text": text}
        })

    index.upsert(vectors)
    print("Inserted successfully")

if __name__ == "__main__":
    embed_and_store()
