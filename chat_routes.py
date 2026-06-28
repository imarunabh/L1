from fastapi import APIRouter
from models.chat_model import (
    ChatRequest,
    ChatResponse
)
from services.gemini_service import (
    GeminiService
)

router = APIRouter()

gemini = GeminiService()


@router.post("/chat")
def chat(request: ChatRequest):

    result = gemini.generate(
        request.prompt
    )

    return ChatResponse(
        response=result
    )