
import hashlib

from langchain_chroma import Chroma
from backend.services.embedding_service import embeddings


def create_vector_store(chunks):
    vector_store = Chroma(
        collection_name="enterprise_documents",
        embedding_function=embeddings,
        persist_directory="vector_db"
    )

    ids = []

    for chunk in chunks:
        unique_text = (
            chunk.metadata.get("source", "")
            + str(chunk.metadata.get("page", ""))
            + chunk.page_content
        )

        chunk_id = hashlib.md5(
            unique_text.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    return vector_store

def get_document_count():
    vector_store = Chroma(
        collection_name="enterprise_documents",
        embedding_function=embeddings,
        persist_directory="vector_db"
    )

    return vector_store._collection.count()


def delete_document(file_path):
    vector_store = Chroma(
        collection_name="enterprise_documents",
        embedding_function=embeddings,
        persist_directory="vector_db"
    )

    vector_store._collection.delete(
        where={"source": file_path}
    )

    return "Document deleted successfully!"
