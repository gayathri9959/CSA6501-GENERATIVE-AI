import os
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# --------------------------------
# 1. Load embedding model
# --------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

# --------------------------------
# 2. Load multiple documents
# --------------------------------

folder = "documents"

documents = []
document_names = []

for filename in os.listdir(folder):

    if filename.endswith(".txt"):

        filepath = os.path.join(folder, filename)

        with open(filepath, "r", encoding="utf-8") as file:
            text = file.read()

        # Split into chunks
        words = text.split()

        for i in range(0, len(words), 50):

            chunk = " ".join(words[i:i + 50])

            documents.append(chunk)
            document_names.append(filename)

print("Documents loaded:", len(set(document_names)))
print("Total chunks:", len(documents))

# --------------------------------
# 3. Generate embeddings
# --------------------------------

embeddings = model.encode(documents)

embeddings = np.array(embeddings).astype("float32")

# --------------------------------
# 4. Create FAISS vector database
# --------------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

# --------------------------------
# 5. Question answering loop
# --------------------------------

while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

    # Generate query embedding
    query_embedding = model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    # Retrieve top 3 chunks
    k = min(3, len(documents))

    distances, indices = index.search(
        query_embedding,
        k
    )

    print("\nRelevant Documents:")
    print("-" * 50)

    for position, index_number in enumerate(indices[0]):

        print(f"\nResult {position + 1}")
        print("Source:", document_names[index_number])
        print("Content:", documents[index_number])
        print("Distance:", round(
            float(distances[0][position]), 4
        ))
