from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# --------------------------------
# 1. Load external document
# --------------------------------

with open("document.txt", "r", encoding="utf-8") as file:
    text = file.read()

# --------------------------------
# 2. Split document into chunks
# --------------------------------

words = text.split()
chunks = []

for i in range(0, len(words), 50):
    chunks.append(" ".join(words[i:i + 50]))

# --------------------------------
# 3. Load embedding model
# --------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

# --------------------------------
# 4. Generate embeddings
# --------------------------------

embeddings = model.encode(chunks)
embeddings = np.array(embeddings).astype("float32")

# --------------------------------
# 5. Create FAISS database
# --------------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# --------------------------------
# 6. Ask question
# --------------------------------

question = input("Ask a question: ")

# --------------------------------
# 7. Retrieve relevant chunks
# --------------------------------

query_embedding = model.encode([question])
query_embedding = np.array(query_embedding).astype("float32")

distances, indices = index.search(
    query_embedding,
    3
)

# --------------------------------
# 8. Display relevant information
# --------------------------------

print("\nRelevant information:")
print("-" * 50)

context = ""

for i in indices[0]:
    print(chunks[i])
    context += chunks[i] + "\n"

# --------------------------------
# 9. Simple answer
# --------------------------------

print("\nAI Assistant:")
print("Based on the document:")
print(context)
