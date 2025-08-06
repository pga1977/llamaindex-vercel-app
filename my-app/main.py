from fastapi import FastAPI, Request
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.readers.file import PyMuPDFReader
import os
import openai

openai.api_key = os.environ.get("OPENAI_API_KEY")

# Soporte para PDF
pdf_reader = PyMuPDFReader()
file_extractor = {".pdf": pdf_reader}


documents = SimpleDirectoryReader("data").load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "RAG App with LlamaIndex on Vercel"}

@app.post("/query")
async def query(request: Request):
    body = await request.json()
    question = body.get("question")
    if not question:
        return {"error": "No question provided"}
    response = query_engine.query(question)
    return {"response": str(response)}
