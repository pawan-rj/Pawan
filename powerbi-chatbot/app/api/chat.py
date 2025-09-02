from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

from app.core.state import chat_service


router = APIRouter()


class ChatMessage(BaseModel):
	conversation_id: Optional[str] = None
	message: str
	temperature: Optional[float] = 0.3
	persona: Optional[str] = "default"


@router.post("/")
async def chat(msg: ChatMessage):
	return await chat_service.handle_message(msg)

