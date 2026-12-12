
import os
import pandas as pd
import numpy as np
import faiss

from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

if not API_KEY:
    raise ValueError("Groq API key not found. Check your .env file.")

# Connect to Groq
client = Groq(api_key=API_KEY)

# 1. Load and clean the FAQ dataset
df = pd.read_csv("data/college_faq.csv")

df = df.drop_duplicates()
df = df.dropna(subset=["question", "answer"])

# 2. Prepare searchable documents
documents = []

for _, row in df.iterrows():
    text = (
        f"Category: {row['category']}. "
        f"Question: {row['question']} "
        f"Answer: {row['answer']}"
    )
    documents.append(text)

print("Total documents:", len(documents))

# 3. Load embedding model
print("Loading embedding model...")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# 4. Generate embeddings
print("Generating embeddings...")

embeddings = embedding_model.encode(
    documents,
    convert_to_numpy=True,
    normalize_embeddings=True
)

embeddings = np.asarray(embeddings, dtype="float32")

# 5. Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(embeddings)

print("FAISS index created successfully!")
print("Total vectors:", index.ntotal)


# 6. Retrieve relevant documents
def search_faq(user_question, top_k=3):

    query_embedding = embedding_model.encode(
        [user_question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding, dtype="float32"
    )

    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1:
            results.append({
                "document": documents[idx],
                "score": float(score)
            })

    return results


# 7. Generate a grounded answer using Groq
def generate_answer(user_question):

    results = search_faq(user_question)

    if not results:
        return "I could not find this information in the provided dataset."

    # Basic relevance check
    if results[0]["score"] < 0.30:
        return "I could not find this information in the provided dataset."

    # Prepare retrieved context
    context = "\n\n".join(
        result["document"] for result in results
    )

    system_prompt = """
    You are a college FAQ assistant.

    Answer the user's question using ONLY the information
    present in the provided context.

    Rules:
    1. Do not use your general knowledge.
    2. Do not invent or assume information.
    3. If the answer is not available in the context,
       reply exactly:
       I could not find this information in the provided dataset.
    4. Give clear and simple answers.
    """

    user_prompt = f"""
    Retrieved Context:
    {context}

    User Question:
    {user_question}

    Answer using only the retrieved context.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content


# 8. Test the complete RAG system
if __name__ == "__main__":

    question = "What is the college hostel fee?"

    print("\nUser Question:", question)

    print("\nGenerating answer...")

    answer = generate_answer(question)

    print("\nChatbot Answer:")
    print(answer)
    


