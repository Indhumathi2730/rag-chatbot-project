from fastapi import FastAPI
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests

app = FastAPI()

# 🔥 Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 🔥 Storage
index = None
chunks = []


@app.get("/")
def home():
    return {"message": "Full RAG with LLM"}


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


# 🔥 Load PDF → Store in FAISS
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

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return {"message": "PDF loaded into FAISS", "chunks": len(chunks)}


# 🔥 Query + LLM
@app.get("/query")
def query_rag(query: str):
    global index, chunks

    if index is None:
        return {"error": "Load PDF first using /load"}

    # 🔹 Retrieve
    query_vector = model.encode([query])
    query_vector = np.array(query_vector)

    k = 3
    distances, indices = index.search(query_vector, k)

    retrieved_chunks = [chunks[i] for i in indices[0]]

    # 🔥 Prompt Augmentation
    context = "\n".join(retrieved_chunks)

    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}

Answer:
"""

    # 🔥 Call LLM (Ollama)
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    return {
        "query": query,
        "retrieved_chunks": retrieved_chunks,
        "final_answer": result["response"]
    }