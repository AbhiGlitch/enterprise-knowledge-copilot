from backend.services.qa_service import get_answer

question = "What is the minimum password length, and when should lost devices be reported?"

result = get_answer(question)

print("\nQuestion:", question)
print("\nAI Answer:\n", result["answer"])

print("\nSources:")
for source in result["sources"]:
    print("File:", source["source"])
    print("Page:", source["page"])
