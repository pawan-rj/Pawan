from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from app.services.analyzer import PowerBIAnalyzer


async def main(path: str) -> None:
	analyzer = PowerBIAnalyzer()
	content = Path(path).read_bytes()
	result = await analyzer.analyze_bytes(content, filename=Path(path).name)
	print(result["summary"])  # noqa: T201


if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("--zip", required=True, help="Path to zipped PBIP folder")
	args = parser.parse_args()
	asyncio.run(main(args.zip))

