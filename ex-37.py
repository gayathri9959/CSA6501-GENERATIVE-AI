from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from transformers import pipeline

# --------------------------------
# 1. Load embedding model
# --------------------------------

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# --------------------------------
# 2. Create knowledge documents
# --------------------------------

documents = [
    "Python is a high-level programming language used for software development, data science, and artificial intelligence.",
    
    "Machine learning is a branch of artificial intelligence that enables computers to learn patterns from data.",
    
    "Deep learning is a subset of machine learning that uses artificial neural networks with multiple layers.",
    
    "Natural language processing, or NLP, enables computers to understand and process human language.",
    
    "Computer vision is a field of artificial intelligence that enables computers to analyze and understand images and videos."
]

# --------------------------------
# 3. Convert documents to embeddings
# --------------------------------

document_embeddings = embedding_model.encode(documents)
document_embeddings = np.array(document_embeddings).astype("float32")

# --------------------------------
# 4. Create FAISS vector database
# --------------------------------

dimension = document_embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(document_embeddings)

# --------------------------------
# 5. Load text generation model
# --------------------------------

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

# --------------------------------
# 6. Ask a question
# --------------------------------

question = input("Ask a question: ")

# --------------------------------
# 7. Convert question to embedding
# --------------------------------

question_embedding = embedding_model.encode([question])
question_embedding = np.array(question_embedding).astype("float32")

# --------------------------------
# 8. Retrieve relevant documents
# --------------------------------

k = 2

distances, indices = index.search(
    question_embedding,
    k
)

retrieved_docs = [
    documents[i]
    for i in indices[0]
]

# --------------------------------
# 9. Create context
# --------------------------------

context = "\n".join(retrieved_docs)

# --------------------------------
# 10. Generate answer using RAG
# --------------------------------

prompt = f"""
Answer the question using only the information provided in the context.

Context:
{context}

Question:
{question}

Answer:
"""

answer = generator(
    prompt,
    max_new_tokens=100
)[0]["generated_text"]

# --------------------------------
# 11. Display results
# --------------------------------

print("\nRetrieved Documents:")
print("-" * 50)

for doc in retrieved_docs:
    print(doc)

print("\nGenerated Answer:")
print("-" * 50)
print(answer)
