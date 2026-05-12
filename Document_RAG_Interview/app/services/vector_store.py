from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from app.config import OPENAI_API_KEY

embedding_model = OpenAIEmbeddings(api_key=OPENAI_API_KEY)

vector_db = None

def create_vector_store(documents):
    global vector_db

    vector_db = FAISS.from_documents(
        documents,
        embedding_model
    )

def similarity_search(query: str, k: int = 3):
    global vector_db

    if vector_db is None:
        return []

    return vector_db.similarity_search(query, k=k)