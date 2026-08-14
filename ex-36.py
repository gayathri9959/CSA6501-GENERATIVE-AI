from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Documents
documents = [
    "Python is a high-level programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "Deep learning uses neural networks to learn complex patterns.",
    "Natural language processing helps computers understand human language.",
    "Computer vision enables computers to understand images and videos."
]

# Generate document embeddings
embeddings = model.encode(documents)
embeddings = np.array(embeddings).astype("float32")

# Create FAISS vector database
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Store document vectors
index.add(embeddings)

print("Documents stored:", index.ntotal)

# Query
query = input("\nEnter your query: ")

# Generate query embedding
query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype("float32")

# Top-K retrieval
k = 3
distances, indices = index.search(query_embedding, k)

# Display results
print("\nTop-K Retrieved Documents:")
print("-" * 50)

for rank, idx in enumerate(indices[0], start=1):
    print(f"{rank}. {documents[idx]}")
    print(f"   Distance: {distances[0][rank-1]:.4f}")
