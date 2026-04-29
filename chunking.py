from fastapi import FastAPI
from pypdf import PdfReader

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Chunking demo"}


# 🔥 Chunking function
def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# 🔥 Read PDF + show ALL chunks
@app.get("/chunk")
def chunk_pdf():
    file_path = "app/rag_test_document.pdf"

    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t

    chunks = chunk_text(text)

    return {
        "total_chunks": len(chunks),
        "chunks": chunks   # 🔥 show all chunks
    }