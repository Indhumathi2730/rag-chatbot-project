from fastapi import FastAPI
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

app = FastAPI()

# 🔥 Load model
model = SentenceTransformer("all-MiniLM-L6-v2")


@app.get("/")
def home():
    return {"message": "Embedding demo"}


# 🔹 Chunking
def chunk_text(text, chunk_size=200, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# 🔥 PDF → Chunk → Embedding
@app.get("/embed")
def embed_pdf():
    file_path = "app/rag_test_document.pdf"

    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t

    chunks = chunk_text(text)

    # 🔥 Embedding step
    embeddings = model.encode(chunks)

    return {
        "total_chunks": len(chunks),
        "vector_dimension": len(embeddings[0]),
        "first_chunk": chunks[0],
        "first_vector_sample": embeddings[0][:5].tolist()  # ✅ fix
    }