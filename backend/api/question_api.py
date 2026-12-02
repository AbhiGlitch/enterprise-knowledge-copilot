from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.qa_service import get_answer

router = APIRouter()


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_question(request: QuestionRequest):

    result = get_answer(request.question)

    return result   