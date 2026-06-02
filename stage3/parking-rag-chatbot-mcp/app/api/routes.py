from fastapi import APIRouter
from pydantic import BaseModel

from app.chatbot.chatbot import ask_chatbot

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    result = ask_chatbot(request.message)

    return result