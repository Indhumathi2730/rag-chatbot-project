from fastapi import FastAPI
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

app = FastAPI()

# 🔥 Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 🔥 Global storage
index = None
chunks = []


@app.get("/")
def home():
    return {"message": "FAISS RAG Demo"}


# 🔹 Chunking
def chunk_text(text, chunk_size=200, overlap=50):
    chunks_list = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks_list.append(chunk)

        start += chunk_size - overlap

    return chunks_list


# 🔥 Load PDF → Chunk → Embed → Store in FAISS
@app.get("/load")
def load_pdf():
    global index, chunks

    file_path = "app/rag_test_document.pdf"

    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t

    chunks = chunk_text(text)

    embeddings = model.encode(chunks)
    embeddings = np.array(embeddings)

    # 🔥 Create FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    # 🔥 Store vectors
    index.add(embeddings)

    return {
        "message": "Stored in FAISS",
        "total_chunks": len(chunks),
        "dimension": dimension
    }


# 🔥 Query (Search)
@app.get("/query")
def query_rag(query: str):
    global index, chunks

    if index is None:
        return {"error": "Load PDF first using /load"}

    # 🔥 Convert query to vector
    query_vector = model.encode([query])
    query_vector = np.array(query_vector)

    # 🔥 Search
    k = 3
    distances, indices = index.search(query_vector, k)

    results = [chunks[i] for i in indices[0]]

    return {
        "query": query,
        "top_results": results
    }