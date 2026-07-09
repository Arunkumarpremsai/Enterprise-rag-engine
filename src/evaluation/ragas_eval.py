from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
from datasets import Dataset
from src.rag.retriever import Retriever
from src.rag.prompt_templates import RAG_PROMPT_TEMPLATE
from ollama import Client as OllamaClient
import os

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
ollama = OllamaClient(host=OLLAMA_HOST)
retriever = Retriever()

def run_ragas_evaluation(question: str, answer: str, ground_truth: str):
    # We need the context that was used to generate this answer for Ragas
    contexts = retriever.get_context(question)
    
    # Format data exactly as Ragas expects
    eval_data = {
        "question": [question],
        "answer": [answer],
        "contexts": [contexts],
        "ground_truth": [ground_truth]
    }
    
    dataset = Dataset.from_dict(eval_data)
    
    # Run Ragas evaluation (Uses LLM under the hood to grade)
    results = evaluate(dataset, metrics=[faithfulness, answer_relevancy])
    
    return {
        "faithfulness": results['faithfulness'][0],
        "answer_relevancy": results['answer_relevancy'][0]
    }