from __future__ import annotations

from typing import Any


class NarrativeGenerator:
	def generate_report_overview(self, model: dict[str, Any]) -> dict[str, Any]:
		pages = model.get("pages", [])
		page_summaries = []
		for page in pages:
			visual_summaries = []
			for visual in page.get("visuals", []):
				visual_summaries.append(self.describe_visual(visual))
			page_summaries.append({
				"page": page.get("title") or page.get("name"),
				"num_visuals": len(page.get("visuals", [])),
				"visuals": visual_summaries,
			})
		return {"title": model.get("title"), "pages": page_summaries}

	def describe_visual(self, visual: dict[str, Any]) -> str:
		title = visual.get("title") or visual.get("id")
		vtype = (visual.get("type") or "visual").replace("_", " ")
		measures = ", ".join(visual.get("measures", [])[:4])
		dimensions = ", ".join(visual.get("dimensions", [])[:4])
		parts: list[str] = [f"{title}: {vtype}"]
		if measures:
			parts.append(f"metrics: {measures}")
		if dimensions:
			parts.append(f"by {dimensions}")
		return "; ".join(parts)

