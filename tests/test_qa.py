from backend.services.qa_service import get_answer

question = "How many annual leave days do employees get, and what is the minimum password length?"

result = get_answer(question)

print("\nQuestion:", question)
print("\nAI Answer:\n", result["answer"])

print("\nSources:")
for source in result["sources"]:
    print("File:", source["source"])
    print("Page:", source["page"])
