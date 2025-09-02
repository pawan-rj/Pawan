from __future__ import annotations

import io
import json
import zipfile
from typing import Any


class PBIPParser:
	async def parse_bytes(self, content: bytes, filename: str | None) -> dict[str, Any]:
		"""Parse zipped pbip directory into a structured model dictionary.

		This is a best-effort, heuristic parser. Power BI pbip structures vary; we
		attempt to read report metadata, pages, and visuals.
		"""
		model: dict[str, Any] = {"title": None, "description": None, "pages": [], "kpis": [], "measures": [], "dimensions": []}

		try:
			with zipfile.ZipFile(io.BytesIO(content)) as zf:
				files = zf.namelist()
				# Report metadata candidate files
				candidates = [p for p in files if p.endswith("report.json") or p.endswith("definition.json")]
				if candidates:
					data = json.loads(zf.read(candidates[0]).decode("utf-8", errors="ignore"))
					model["title"] = data.get("name") or data.get("displayName")
					model["description"] = data.get("description")

				# Pages/visuals
				page_visual_files = [p for p in files if "/report/" in p and "/visuals/" in p and p.endswith(".json")]
				pages_index: dict[str, dict[str, Any]] = {}
				for path in page_visual_files:
					try:
						obj = json.loads(zf.read(path).decode("utf-8", errors="ignore"))
					except Exception:
						continue
					page_name = path.split("/report/")[-1].split("/")[0]
					page = pages_index.setdefault(page_name, {"name": page_name, "title": None, "index": len(pages_index), "visuals": []})
					visual_type = obj.get("type") or obj.get("chartType") or obj.get("visualType")
					title = None
					try:
						title = obj.get("objects", {}).get("title", [{}])[0].get("properties", {}).get("text", {}).get("expr", {}).get("Literal", {}).get("Value")
					except Exception:
						pass
					measures: list[str] = []
					dimensions: list[str] = []
					for d in obj.get("dataRoles", []) or obj.get("roleMappings", []):
						try:
							fields = d.get("displayName") or d.get("fields") or []
							if isinstance(fields, list):
								for f in fields:
									name = f.get("name") or f.get("column") or f.get("measure")
									if name:
										(dimensions if f.get("type") == "column" else measures).append(name)
						except Exception:
							continue
					page["visuals"].append({
						"id": obj.get("name") or obj.get("uid") or path.split("/")[-1].replace(".json", ""),
						"type": visual_type,
						"title": title,
						"measures": measures,
						"dimensions": dimensions,
					})

				model["pages"] = list(pages_index.values())
		except zipfile.BadZipFile:
			# Not a zip; return empty model
			pass

		return model

