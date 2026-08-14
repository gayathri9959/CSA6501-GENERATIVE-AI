from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# -----------------------------
# 1. Document Loading
# -----------------------------

documents = [
    "Python is a high-level programming language used for software development.",
    "Machine learning enables computers to learn patterns from data.",
    "Deep learning uses neural networks with multiple layers.",
    "Natural Language Processing helps computers understand human language.",
    "Computer vision enables computers to analyze images and videos."
]

# -----------------------------
# 2. Text Chunking
# -----------------------------

chunks = []

for document in documents:
    words = document.split()

    # Create small chunks
    for i in range(0, len(words), 10):
        chunk = " ".join(words[i:i + 10])
        chunks.append(chunk)

# -----------------------------
# 3. Generate Embeddings
# -----------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)
embeddings = np.array(embeddings).astype("float32")

# -----------------------------
# 4. Create Vector Database
# -----------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("Number of chunks stored:", index.ntotal)

# -----------------------------
# 5. User Question
# -----------------------------

question = input("\nAsk a question: ")

# -----------------------------
# 6. Retrieve Relevant Chunks
# -----------------------------

query_embedding = model.encode([question])
query_embedding = np.array(query_embedding).astype("float32")

k = 3

distances, indices = index.search(
    query_embedding,
    k
)

context = ""

for i in indices[0]:
    context += chunks[i] + "\n"

# -----------------------------
# 7. Answer Generation
# -----------------------------

print("\nRetrieved Context:")
print(context)

print("Answer:")
print("Based on the retrieved context:")
print(context)
