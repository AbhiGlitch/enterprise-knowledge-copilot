
from backend.services.document_service import load_document
from backend.services.chunk_service import split_documents
from backend.services.vector_store_service import create_vector_store

file_paths = [
    "documents/enterprise_it_security_guide.txt"
]

all_documents = []

for file_path in file_paths:
    documents = load_document(file_path)
    all_documents.extend(documents)

chunks = split_documents(all_documents)

create_vector_store(chunks)

print("Total documents:", len(file_paths))
print("Total pages/files loaded:", len(all_documents))
print("Total chunks:", len(chunks))
print("Vector database updated successfully!")
