from __future__ import annotations

from typing import Any

from app.services.memory import ChatMemory
from app.services.narrative import NarrativeGenerator


class ChatService:
	def __init__(self) -> None:
		self.memory = ChatMemory()
		self.narrative = NarrativeGenerator()
		self.latest_model_by_conversation: dict[str, dict[str, Any]] = {}

	def register_model(self, conversation_id: str, model: dict[str, Any]) -> None:
		self.latest_model_by_conversation[conversation_id] = model

	async def handle_message(self, msg: Any) -> dict[str, Any]:
		conversation_id = msg.conversation_id or self.memory.start()
		self.memory.add(conversation_id, "user", msg.message)
		model = self.latest_model_by_conversation.get(conversation_id)
		if model is None:
			response = "Upload a Power BI report (.pbip zip) via /analyze first."
		else:
			summary = self.narrative.generate_report_overview(model)
			response = self.answer_from_summary(msg.message, summary)
		self.memory.add(conversation_id, "assistant", response)
		return {"conversation_id": conversation_id, "response": response}

	def answer_from_summary(self, question: str, summary: dict[str, Any]) -> str:
		q = question.lower()
		pages = summary.get("pages", [])
		if "how many" in q and "page" in q:
			return f"The report has {len(pages)} pages."
		if q.startswith("list pages") or q.startswith("what pages"):
			return ", ".join([p.get("page", "") for p in pages]) or "No pages detected."
		return f"Report '{summary.get('title') or 'Untitled'}' with {len(pages)} pages. Ask about a page or visual."

