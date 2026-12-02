from backend.services.retrieval_service import search_documents

question = "What is the course name and course year?"

results = search_documents(question)

for result in results:
    print("\nContent:", result.page_content)
    print("Source:", result.metadata["source"])
    print("Page:", result.metadata["page_label"])
    print("----------------------")