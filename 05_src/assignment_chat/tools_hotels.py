from langchain.tools import tool
from openai import OpenAI
import chromadb
import os

client = OpenAI(
    base_url="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
    api_key="any value",
    default_headers={"x-api-key": os.getenv('API_GATEWAY_KEY')}
)

chroma_client = chromadb.PersistentClient(path="./assignment_chat/chroma_db")
collection = chroma_client.get_or_create_collection(name="hotel_reviews")

def get_embedding(text, model="text-embedding-3-small"):
    text = text.replace("\n", " ")
    return client.embeddings.create(input=[text], model=model).data[0].embedding

@tool
def get_hotel_reviews(query: str, n_results: int = 3) -> list[dict]:
    """
    Searches hotel reviews semantically to answer questions about guest experiences.
    query: the user's natural language question about hotels.
    n_results: number of matching reviews to return.
    """
    query_embedding = get_embedding(query)
    results = collection.query(query_embeddings=[query_embedding], n_results=n_results)
    return [
        {"review": text, "rating": meta.get("ratings")}
        for text, meta in zip(results['documents'][0], results['metadatas'][0])
    ]