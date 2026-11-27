from google import genai
import numpy as np
from functools import lru_cache
from sentence_transformers import SentenceTransformer


# Load AI embedding model
@lru_cache(maxsize=1)
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


# Generate embeddings for document chunks
def create_embeddings(chunks):

    model = load_model()

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings


# Search for relevant document content
def retrieve_relevant_chunks(
    question,
    chunks,
    embeddings,
    top_k=3
):

    model = load_model()

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )[0]

    similarities = np.dot(
        embeddings,
        question_embedding
    )

    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:

        results.append({
            "text": chunks[index]["text"],
            "page": chunks[index]["page"],
            "score": float(similarities[index])
        })

    return results


# Generate answers using Google Gemini

# Generate answers using Google Gemini
def generate_answer(question, retrieved_chunks, api_key):

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

    # Extract relevant context with page numbers
    context = "\n\n".join(
        [
            f"Page {chunk['page']}:\n{chunk['text']}"
            for chunk in retrieved_chunks
        ]
    )

    # Create prompt
    prompt = f"""
    You are a helpful Personal AI Knowledge Assistant.

    Answer the user's question using ONLY the
    provided document context.

    DOCUMENT CONTEXT:
    {context}

    USER QUESTION:
    {question}

    INSTRUCTIONS:
    1. Give a clear and simple answer.
    2. Use the document context.
    3. Mention relevant page numbers.
    4. If the answer is not in the document,
       clearly say that the information is unavailable.
    """

    # Generate Gemini response
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Gemini API Error: {e}"
