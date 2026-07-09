import os
import chromadb
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
DB_PATH = os.getenv("DB_PATH", "../data/db")

def run_ingestion():
    print("Loading documents...")
    loader = TextLoader("data/company_policy.txt")
    docs = loader.load()

    print("Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
    chunks = text_splitter.split_documents(docs)

    print(f"Creating embeddings for {len(chunks)} chunks using Ollama...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url=OLLAMA_HOST)
    
    # MANUALLY generate embeddings using Ollama to force it to NOT use MiniLM
    print("Generating Ollama embeddings...")
    texts = [chunk.page_content for chunk in chunks]
    embeddings_list = embeddings.embed_documents(texts)

    print("Saving to ChromaDB...")
    client = chromadb.PersistentClient(path=DB_PATH)
    
    try:
        client.delete_collection(name="company_docs")
    except ValueError:
        pass
        
    # Tell ChromaDB to NOT use any embedding function
    collection = client.get_or_create_collection(name="company_docs", embedding_function=None)
    
    ids = [str(i) for i in range(len(texts))]
    
    # Save the pre-calculated Ollama embeddings directly
    collection.add(
        documents=texts, 
        embeddings=embeddings_list,
        ids=ids
    )
    print("Ingestion complete!")

if __name__ == "__main__":
    run_ingestion()