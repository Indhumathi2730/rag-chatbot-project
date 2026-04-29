from fastapi import FastAPI
from pypdf import PdfReader 

app = FastAPI()
@app.get('/')

def home():
    return {"Message":"Server is Working!"}

# New: Read PDF

@app.get("/read-pdf")
def read_pdf():
    filepath = r"C:\Users\luna love\Documents\Gen_AI\app\rag_test_document.pdf"
    reader = PdfReader(filepath)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text = text+t

    return{
        "messages" : "PDF Read Successfully",
        "Text" : len(text),
        "Preview": text[0:300] # First 300 characters
    }
