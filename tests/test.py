from backend.services.llm_service import model

response = model.invoke("what is Rag")

print(response.content)