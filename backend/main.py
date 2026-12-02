from fastapi import FastAPI
from backend.api.document_api import router as document_router
from backend.api.question_api import router as question_router

app = FastAPI(
    title="Enterprise Knowledge Copilot",
    description="Document-based AI Question Answering System"
)

app.include_router(document_router, prefix="/documents", tags=["Documents"])

app.include_router(question_router, prefix="/questions", tags=["Questions"])


@app.get("/")
def home():
    return {"message": "Enterprise Knowledge Copilot API is running"}