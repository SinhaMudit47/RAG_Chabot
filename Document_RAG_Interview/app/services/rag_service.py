from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.services.vector_store import create_vector_store, similarity_search

def process_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    create_vector_store(chunks)

def retrieve_context(query: str):

    docs = similarity_search(query)

    if not docs:
        return ""

    return "\n\n".join([doc.page_content for doc in docs])