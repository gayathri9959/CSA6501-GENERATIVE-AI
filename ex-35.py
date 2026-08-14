from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Create documents
documents = [
    "Python is a popular programming language.",
    "Machine learning allows computers to learn from data.",
    "Deep learning uses neural networks.",
    "Artificial intelligence is used in healthcare.",
    "Football is a popular sport around the world."
]

# 3. Generate document embeddings
embeddings = model.encode(documents)

# Convert embeddings to NumPy float32
embeddings = np.array(embeddings).astype("float32")

# 4. Create FAISS vector index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# 5. Add document vectors to FAISS
index.add(embeddings)

print("Number of vectors in database:", index.ntotal)

# 6. Get query from user
query = input("\nEnter your search query: ")

# 7. Generate query embedding
query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype("float32")

# 8. Search for the most similar documents
k = 3
distances, indices = index.search(query_embedding, k)

# 9. Display retrieved documents
print("\nMost Similar Documents:")
print("-" * 50)

for i in range(k):
    print(f"{i + 1}. {documents[indices[0][i]]}")
    print(f"   Distance: {distances[0][i]:.4f}")
