Enterprise RAG Engine with MLOps Evaluation
A production-grade Retrieval-Augmented Generation (RAG) system built with Python, FastAPI, Llama-3, and ChromaDB. Designed to showcase MLOps best practices, including automated hallucination evaluation using the RAGAS framework, and infrastructure-as-code deployment via Docker and Kubernetes.

🏗️ Architecture
LLM Backend: Ollama running Llama-3 (Zero external API costs, total data privacy).
Vector Database: ChromaDB (Persistent storage).
Embeddings: nomic-embed-text via Ollama.
Evaluation: RAGAS (Faithfulness & Answer Relevancy metrics).
Orchestration: Docker Compose (Local) & Kubernetes (Production).
🚀 Local Development (Docker Compose)
Prerequisites: Install Ollama locally.

Start Infrastructure:
docker-compose up -d
Download Models into the Ollama Container:
bash

docker-compose exec ollama ollama pull gemma4:e4b
docker-compose exec ollama ollama pull nomic-embed-text
Ingest Data: (Open a new terminal)
bash

docker-compose exec api python -m src.ingestion.pipeline
Access API: Go to http://localhost:8000/docs
☸️ Kubernetes Deployment
Prerequisites: Docker Desktop with Kubernetes enabled.

Build API Image:
bash

docker build -t rag-api:v1 .
Deploy Ollama:
bash

kubectl apply -f k8s/ollama-deployment.yaml
# Wait for pod to be 'Running', then pull models:
kubectl exec -it deployment/ollama-deployment -- ollama pull gemma4:e4b
kubectl exec -it deployment/ollama-deployment -- ollama pull nomic-embed-text
Deploy RAG API:
bash

kubectl apply -f k8s/api-deployment.yaml
kubectl apply -f k8s/api-service.yaml
Ingest Data via K8s Pod:
bash

kubectl exec -it deployment/rag-api-deployment -- python -m src.ingestion.pipeline
Access API: Go to http://localhost:30001/docs
🧪 The MLOps Differentiator: Automated Evaluation
Instead of just guessing if the LLM is hallucinating, this project integrates the /evaluate endpoint.
It uses the RAGAS framework to automatically grade the LLM's output on:

Faithfulness: Did the answer rely only on the provided context?
Answer Relevancy: Is the answer actually addressing the user's question?
Test it by sending a POST request to /evaluate with a question and ground_truth.

text


---

### How to run this immediately (Local Docker Compose method - Easiest):

1. Open your terminal in the root `enterprise-rag-engine` folder.
2. Make sure you created an empty folder called `db` inside `data/` (`mkdir data/db`). ChromaDB needs somewhere to save files locally.
3. Run: `docker-compose up --build`
4. Wait for it to finish, then in a new terminal tab, run:
   `docker-compose exec ollama ollama pull gemma4:e4b`
5. Then run:
   `docker-compose exec api python -m src.ingestion.pipeline`
6. Go to `http://localhost:8000/docs` and test the `/chat` endpoint!