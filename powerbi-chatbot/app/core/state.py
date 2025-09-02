from __future__ import annotations

from app.services.chat_service import ChatService


# Simple global state singleton for the API process
chat_service = ChatService()

