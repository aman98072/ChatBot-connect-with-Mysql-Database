from fastapi import APIRouter
from app.services.chat import chat
from app.models.schemas import ChatRequest

# Router object
router = APIRouter()

@router.post("/chat")
def chatBot(request: ChatRequest):
    text = request.text
    response = chat(text)
    return response