from fastapi import FastAPI,UploadFile,File

app = FastAPI()
@app.get('/')

def home():
    return {"messages: API is working!"}
