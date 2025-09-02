from __future__ import annotations
from typing import Any

from fastapi import UploadFile

from app.services.pbip_parser import PBIPParser
from app.services.narrative import NarrativeGenerator


class PowerBIAnalyzer:
	def __init__(self) -> None:
		self.parser = PBIPParser()
		self.narrative = NarrativeGenerator()

	async def analyze_upload(self, file: UploadFile) -> dict[str, Any]:
		content = await file.read()
		return await self.analyze_bytes(content, filename=file.filename)

	async def analyze_bytes(self, content: bytes, filename: str | None = None) -> dict[str, Any]:
		model = await self.parser.parse_bytes(content, filename)
		summary = self.narrative.generate_report_overview(model)
		return {"model": model, "summary": summary}

