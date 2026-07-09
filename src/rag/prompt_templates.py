RAG_PROMPT_TEMPLATE = """You are a helpful enterprise assistant. Answer the question based ONLY on the following context. 
If the answer is not in the context, say "I don't have that information in my knowledge base."

Context:
{context}

Question: {question}

Answer:"""