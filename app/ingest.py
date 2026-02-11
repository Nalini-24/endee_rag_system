from pathlib import Path

def load_and_chunk(chunk_size=200, overlap=50):
    docs = []
    base_path = Path("data/documents")

    for file in base_path.glob("*.txt"):
        text = file.read_text(encoding="utf-8")
        words = text.split()

        start = 0
        while start < len(words):
            chunk = words[start:start + chunk_size]
            docs.append(" ".join(chunk))
            start += chunk_size - overlap

    return docs

if __name__ == "__main__":
    chunks = load_and_chunk()
    print(f"Loaded {len(chunks)} chunks")
