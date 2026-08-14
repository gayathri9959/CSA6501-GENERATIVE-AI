# Install first:
# pip install sentence-transformers

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Documents to search
documents = [
    "Python is a popular programming language.",
    "Machine learning allows computers to learn from data.",
    "Deep learning uses neural networks.",
    "The weather is sunny today.",
    "Artificial intelligence is used in many applications."
]

# 3. Generate embeddings
document_embeddings = model.encode(documents)

# 4. User's search query
query = "How do computers learn from data?"

# 5. Generate embedding for the query
query_embedding = model.encode([query])

# 6. Calculate cosine similarity
similarities = cosine_similarity(
    query_embedding,
    document_embeddings
)[0]

# 7. Sort documents by similarity
results = sorted(
    zip(documents, similarities),
    key=lambda x: x[1],
    reverse=True
)

# 8. Display results
print("Semantic Search Results:\n")

for document, score in results:
    print(f"Score: {score:.4f}")
    print(f"Text : {document}\n")
