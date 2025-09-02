from __future__ import annotations

from typing import Dict, List
import uuid


class ChatMemory:
	def __init__(self) -> None:
		self.buffers: Dict[str, List[dict[str, str]]] = {}

	def start(self) -> str:
		cid = str(uuid.uuid4())
		self.buffers[cid] = []
		return cid

	def add(self, conversation_id: str, role: str, content: str) -> None:
		self.buffers.setdefault(conversation_id, []).append({"role": role, "content": content})

	def get(self, conversation_id: str) -> List[dict[str, str]]:
		return self.buffers.get(conversation_id, [])

