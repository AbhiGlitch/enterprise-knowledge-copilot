from backend.services.retrieval_service import search_documents

question = "What are the security guidelines?"

results = search_documents(question)

for result in results:
    print("\nContent:", result.page_content)
    print("Source:", result.metadata["source"])
    print("Page:", result.metadata.get("page_label", "N/A"))
    print("----------------------")
