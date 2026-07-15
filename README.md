
# Enterprise RAG Engine with MLOps Evaluation

A production-grade **Retrieval-Augmented Generation (RAG)** system built with **Python**, **FastAPI**, **Llama 3**, **ChromaDB**, and **Ollama**. This project demonstrates enterprise-ready AI application development by combining Retrieval-Augmented Generation with **MLOps best practices**, including automated evaluation using the **RAGAS** framework and production deployment using **Docker** and **Kubernetes**.

Designed for scalable, private, and cost-effective LLM applications with zero external API dependencies.

---

## ✨ Features

- 🔍 Retrieval-Augmented Generation (RAG)
- 🤖 Local LLM inference using Ollama
- 📚 Persistent vector storage with ChromaDB
- 🧩 Semantic search using `nomic-embed-text`
- 📊 Automated evaluation with RAGAS
- 📈 Faithfulness & Answer Relevancy scoring
- ⚡ FastAPI REST API
- 🐳 Docker Compose for local development
- ☸️ Kubernetes deployment
- 🔒 Fully offline, privacy-first architecture
- 🚀 Production-ready MLOps workflow

---

# 🏗️ System Architecture

```mermaid
flowchart LR

A[Documents]
--> B[Ingestion Pipeline]

B --> C[Chunking]

C --> D[Embeddings<br/>nomic-embed-text]

D --> E[ChromaDB]

User --> F[FastAPI]

F --> G[Retriever]

G --> E

G --> H[gemma4:e4b via Ollama]

H --> I[Generated Answer]

I --> J[RAGAS Evaluation]

J --> K[Faithfulness]

J --> L[Answer Relevancy]
```

---

# 🛠 Technology Stack

| Category | Technology |
|------------|------------|
| Backend | FastAPI |
| API Server | Uvicorn |
| LLM | gemma4:e4b (Ollama) |
| Embeddings | nomic-embed-text |
| Vector Database | ChromaDB |
| Evaluation | RAGAS |
| Framework | LangChain |
| Data Processing | Python |
| Containerization | Docker |
| Orchestration | Kubernetes |
| Deployment | Docker Compose |

---

# 📂 Project Structure

```text
enterprise-rag-engine/
│
├── src/
│   ├── api/
│   ├── ingestion/
│   ├── retrieval/
│   ├── evaluation/
│   ├── models/
│   └── utils/
│
├── data/
│   ├── documents/
│   └── db/
│
├── k8s/
│   ├── api-deployment.yaml
│   ├── api-service.yaml
│   └── ollama-deployment.yaml
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 🚀 Getting Started

## Prerequisites

- Python 3.11+
- Docker Desktop
- Docker Compose
- Ollama
- Kubernetes (Optional)

---

# 🐳 Local Development (Docker Compose)

## 1. Clone Repository

```bash
git clone https://github.com/<your-username>/enterprise-rag-engine.git

cd enterprise-rag-engine
```

---

## 2. Create Persistent Database Folder

```bash
mkdir -p data/db
```

This directory stores the persistent ChromaDB vector database.

---

## 3. Start Infrastructure

```bash
docker-compose up --build
```

---

## 4. Download LLM Models

Open another terminal.

```bash
docker-compose exec ollama ollama pull gemma4:e4b

docker-compose exec ollama ollama pull nomic-embed-text
```

---

## 5. Ingest Documents

```bash
docker-compose exec api python -m src.ingestion.pipeline
```

This command:

- Reads documents
- Splits text into chunks
- Creates embeddings
- Stores vectors inside ChromaDB

---

## 6. Access API

Swagger UI

```
http://localhost:8000/docs
```

---

# ☸️ Kubernetes Deployment

## Prerequisites

- Docker Desktop
- Kubernetes enabled
- kubectl installed

---

## Build API Image

```bash
docker build -t rag-api:v1 .
```

---

## Deploy Ollama

```bash
kubectl apply -f k8s/ollama-deployment.yaml
```

Wait until the pod status becomes **Running**.

---

## Download Models

```bash
kubectl exec -it deployment/ollama-deployment -- ollama pull gemma4:e4b

kubectl exec -it deployment/ollama-deployment -- ollama pull nomic-embed-text
```

---

## Deploy API

```bash
kubectl apply -f k8s/api-deployment.yaml

kubectl apply -f k8s/api-service.yaml
```

---

## Ingest Documents

```bash
kubectl exec -it deployment/rag-api-deployment -- python -m src.ingestion.pipeline
```

---

## Access API

```
http://localhost:30001/docs
```

---

# 📖 API Endpoints

## Health Check

```
GET /
```

---

## Health Status

```
GET /health
```

---

## Chat

```
POST /chat
```

### Request

```json
{
    "question": "What are the key responsibilities of a Data Scientist?"
}
```

### Response

```json
{
    "answer": "A Data Scientist is responsible for collecting, processing, analyzing, and modeling data to solve business problems.",
    "sources": [
        "job_description.pdf"
    ]
}
```

---

## Evaluate

```
POST /evaluate
```

### Request

```json
{
    "question": "What is Retrieval-Augmented Generation?",
    "ground_truth": "Retrieval-Augmented Generation combines external knowledge retrieval with large language models."
}
```

### Response

```json
{
    "faithfulness": 0.95,
    "answer_relevancy": 0.97
}
```

---

# 🔍 Retrieval Workflow

```mermaid
flowchart TD

    A[Documents] --> B[Chunking]
    B --> C[Embeddings]
    C --> D[ChromaDB]

    E[User Question] --> F[Retriever]
    F --> D
    D --> G[Relevant Chunks]
    G --> H[gemma4:e4b]
    H --> I[Generated Answer]
```

# 🧪 MLOps Evaluation Pipeline

Unlike traditional RAG systems that rely on manual inspection, this project integrates **RAGAS** for automated quality evaluation.

The `/evaluate` endpoint measures:

### ✅ Faithfulness

Determines whether the generated answer is fully supported by the retrieved context, helping identify hallucinations.

---

### ✅ Answer Relevancy

Measures how well the generated response answers the user's original question.

---

## Evaluation Workflow

```mermaid
flowchart LR

    A[Question] --> B[Retriever]
    B --> C[Retrieved Context]
    C --> D[gemma4:e4b]

    D --> E[Generated Answer]

    E --> F[RAGAS]
    G[Ground Truth] --> F

    F --> H[Faithfulness]
    F --> I[Answer Relevancy]
```

# 📊 Architecture Components

| Component | Purpose |
|------------|---------|
| Ollama | Local LLM inference |
| Llama 3 | Answer generation |
| nomic-embed-text | Text embeddings |
| ChromaDB | Vector storage |
| LangChain | RAG orchestration |
| FastAPI | REST API |
| Docker | Containerization |
| Kubernetes | Production deployment |
| RAGAS | Automated evaluation |

---

# ⚡ Performance Highlights

| Metric | Value |
|----------|---------|
| LLM | gemma4:e4b |
| Embedding Model | nomic-embed-text |
| Vector Database | ChromaDB |
| Deployment | Docker & Kubernetes |
| API Framework | FastAPI |
| Evaluation | RAGAS |
| External API Cost | $0 |
| Data Privacy | 100% Local |

---

# 🔒 Privacy & Security

- Fully offline inference
- No OpenAI API required
- No external API costs
- Local vector storage
- Enterprise-ready architecture
- Secure Kubernetes deployment

---

# 📈 Future Improvements

- Hybrid Retrieval (BM25 + Dense Retrieval)
- Cross-Encoder Reranking
- Multi-document Question Answering
- Streaming Responses
- Authentication & Authorization
- Prometheus & Grafana Monitoring
- MLflow Experiment Tracking
- CI/CD with GitHub Actions
- Distributed Vector Databases
- GPU Inference Optimization

---

# 🧪 Example Commands

## Start Services

```bash
docker-compose up --build
```

---

## Download Models

```bash
docker-compose exec ollama ollama pull gemma4:e4b

docker-compose exec ollama ollama pull nomic-embed-text
```

---

## Ingest Data

```bash
docker-compose exec api python -m src.ingestion.pipeline
```

---

## Test Chat Endpoint

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{
"question":"Explain Retrieval-Augmented Generation."
}'
```

---

## Test Evaluation Endpoint

```bash
curl -X POST http://localhost:8000/evaluate \
-H "Content-Type: application/json" \
-d '{
"question":"What is RAG?",
"ground_truth":"Retrieval-Augmented Generation combines retrieval with LLMs."
}'
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push your changes

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---




# 👨‍💻 Author

**Arun**

AI Engineer | MLOps | Retrieval-Augmented Generation | LLM Applications

**GitHub:** https://github.com/Arunkumarpremsai

**LinkedIn:** https://linkedin.com/in/arunkumarpremsai
````
