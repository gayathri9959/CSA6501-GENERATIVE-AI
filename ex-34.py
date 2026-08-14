from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Documents
documents = [
    "Python is a programming language used for software development.",
    "Machine learning enables computers to learn from data.",
    "Deep learning uses artificial neural networks.",
    "Artificial intelligence is used in healthcare and education.",
    "Football is a popular sport played around the world."
]

# Generate embeddings for documents
document_embeddings = model.encode(documents)

# Get query from user
query = input("Enter your search query: ")

# Generate embedding for query
query_embedding = model.encode([query])

# Calculate cosine similarity
similarity_scores = cosine_similarity(
    query_embedding,
    document_embeddings
)[0]

# Rank documents according to similarity
results = sorted(
    zip(documents, similarity_scores),
    key=lambda x: x[1],
    reverse=True
)

# Display results
print("\nSemantic Search Results:")
print("-" * 50)

for i, (document, score) in enumerate(results, start=1):
    print(f"{i}. {document}")
    print(f"   Similarity Score: {score:.4f}")
