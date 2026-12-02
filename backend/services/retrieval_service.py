from langchain_chroma import Chroma
from backend.services.embedding_service import embeddings


def search_documents(question):
    vector_store = Chroma(
        collection_name="enterprise_documents",
        embedding_function=embeddings,
        persist_directory="vector_db"
    )

    results = vector_store.similarity_search(
        question, 
        k=3
    )

    return results