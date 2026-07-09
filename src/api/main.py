import os
import time
from fastapi import FastAPI
from ollama import Client as OllamaClient

# Only import what we need
from src.api.schemas import ChatRequest
from src.rag.retriever import Retriever
from src.rag.prompt_templates import RAG_PROMPT_TEMPLATE

app = FastAPI(title="Enterprise RAG API", version="1.0")

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
ollama = OllamaClient(host=OLLAMA_HOST)
retriever = Retriever()

@app.on_event("startup")
def startup_event():
    print(f"Connecting to Ollama at {OLLAMA_HOST}...")
    while True:
        try:
            ollama.list()
            print("Ollama is connected!")
            break
        except Exception as e:
            print(f"Waiting for Ollama... ({e})")
            time.sleep(3)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: ChatRequest):
    # 1. Retrieve context from ChromaDB
    contexts = retriever.get_context(request.question)
    context_str = "\n".join(contexts)
    
    # 2. Generate answer using Llama3
    prompt = RAG_PROMPT_TEMPLATE.format(context=context_str, question=request.question)
    response = ollama.generate(model="gemma4:e4b", prompt=prompt)
    
    return {
        "question": request.question,
        "answer": response['response'],
        "context_used": contexts
    }