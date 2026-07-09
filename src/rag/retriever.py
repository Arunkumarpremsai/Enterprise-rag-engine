import os
import chromadb
from langchain_community.embeddings import OllamaEmbeddings

# Use environment variable to switch between localhost (Docker) and K8s service
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
DB_PATH = os.getenv("DB_PATH", "../data/db")

class Retriever:
    def __init__(self):
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url=OLLAMA_HOST)
        self.client = chromadb.PersistentClient(path=DB_PATH)
        self.collection = self.client.get_or_create_collection(name="company_docs")
    
    def get_context(self, question: str, k: int = 2) -> list[str]:
        query_embedding = self.embeddings.embed_query(question)
        results = self.collection.query(
            query_embeddings=[query_embedding], 
            n_results=k
        )
        if not results['documents'][0]:
            return ["No context found."]
        return results['documents'][0]