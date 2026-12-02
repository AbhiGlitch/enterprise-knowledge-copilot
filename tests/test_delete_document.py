from backend.services.vector_store_service import (
    delete_document,
    get_document_count
)

print("Before deletion:", get_document_count())

result = delete_document(
    "documents/enterprise_it_security_guide.txt"
)

print(result)
print("After deletion:", get_document_count())