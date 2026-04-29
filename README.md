# 🤖 RAG Chatbot (PDF Question Answering)

## 📌 Overview

This project implements an **end-to-end Retrieval-Augmented Generation (RAG) system** that allows users to ask questions based on a PDF document.

It combines:

* 📄 Document processing (PDF)
* ✂️ Chunking
* 🧠 Embeddings (Sentence Transformers)
* 🔍 Vector Search (FAISS)
* 💬 Answer Generation (Ollama - Llama3)
* 🌐 UI (Streamlit)

---

## 🚀 Features

* Upload & process PDF documents
* Intelligent text chunking with overlap
* Embedding generation using transformer models
* Fast similarity search using FAISS
* Top-K retrieval of relevant chunks
* Context-aware answer generation using LLM
* Interactive UI with Streamlit

---

## 🧠 Architecture

```
User Query
     ↓
Embedding (query)
     ↓
FAISS Vector Search 🔍
     ↓
Top-K Relevant Chunks
     ↓
Prompt Augmentation
     ↓
LLM (Ollama - Llama3)
     ↓
Final Answer 💬
```

---

## 🛠️ Tech Stack

* Python
* FastAPI (Backend API)
* Streamlit (Frontend UI)
* FAISS (Vector Database)
* Sentence Transformers (Embeddings)
* Ollama (Local LLM - Llama3)
* PyPDF (PDF Processing)

---

## 📂 Project Structure

```
Gen_AI/
│
├── app/
│   ├── main.py          # FastAPI backend (RAG pipeline)
│   ├── rag_test_document.pdf
│
├── ui.py               # Streamlit frontend
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-chatbot-project.git
cd rag-chatbot-project
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install & Run Ollama (LLM)

* Download: https://ollama.com
* Pull model:

```bash
ollama pull llama3
```

* Start service:

```bash
ollama serve
```

---

### 5️⃣ Run Backend (FastAPI)

```bash
python -m uvicorn app.main:app --reload
```

---

### 6️⃣ Run Frontend (Streamlit)

```bash
streamlit run ui.py
```

---

## 🌐 Usage

### Step 1: Load PDF

```
http://127.0.0.1:8000/load
```

### Step 2: Ask Question

```
http://127.0.0.1:8000/query?query=Your Question
```

Or use Streamlit UI:

```
http://localhost:8501
```

---

## 💡 Example Queries

* How many leaves do employees have?
* What are the working hours?
* Is remote work allowed?
* What benefits do employees get?

---

## 📊 Sample Output

```json
{
  "answer": "Employees are entitled to 20 paid leaves per year."
}
```

---

## 🎯 Key Concepts Demonstrated

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Vector Databases (FAISS)
* Embeddings
* Prompt Engineering
* LLM Integration

---

## 🚀 Future Improvements

* Add file upload in UI
* Support multiple PDFs
* Chat history memory
* Better prompt tuning
* Deployment (AWS / Docker)

---

## 👤 Author

**Indhumathi P**

---


