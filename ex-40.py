from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import pipeline

# --------------------------------
# 1. Knowledge base
# --------------------------------

documents = [
    "Python is a high-level programming language.",
    "Python lists are ordered and mutable collections.",
    "Python tuples are ordered and immutable collections.",
    "Python dictionaries store data using key-value pairs.",
    "Python functions are reusable blocks of code.",
    "Python loops are used to repeat a block of code.",
    "Python classes are used to implement object-oriented programming."
]

# --------------------------------
# 2. Create embeddings
# --------------------------------

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# --------------------------------
# 3. Create vector database
# --------------------------------

vector_db = FAISS.from_texts(
    documents,
    embeddings
)

# --------------------------------
# 4. Load LLM
# --------------------------------

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

# --------------------------------
# 5. Conversation history
# --------------------------------

chat_history = []

# --------------------------------
# 6. Context-aware chatbot
# --------------------------------

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Retrieve relevant information
    results = vector_db.similarity_search(
        question,
        k=2
    )

    context = "\n".join(
        [result.page_content for result in results]
    )

    # Add previous conversation
    history = "\n".join(chat_history)

    # Create prompt
    prompt = f"""
You are a Python learning assistant.

Use the context and conversation history to answer the question.

Context:
{context}

Conversation History:
{history}

Question:
{question}

Answer:
"""

    # Generate answer
    response = generator(
        prompt,
        max_new_tokens=100
    )[0]["generated_text"]

    print("\nChatbot:", response)

    # Store conversation
    chat_history.append(
        f"User: {question}\nAssistant: {response}"
    )
