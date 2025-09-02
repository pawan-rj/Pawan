from __future__ import annotations
from typing import List, Optional
from dataclasses import dataclass, field


@dataclass
class Visual:
	id: str
	type: str
	title: Optional[str]
	measures: List[str] = field(default_factory=list)
	dimensions: List[str] = field(default_factory=list)


@dataclass
class ReportPage:
	name: str
	title: Optional[str]
	index: int
	visuals: List[Visual] = field(default_factory=list)


@dataclass
class ReportModel:
	title: Optional[str]
	description: Optional[str]
	pages: List[ReportPage] = field(default_factory=list)
	kpis: List[str] = field(default_factory=list)
	measures: List[str] = field(default_factory=list)
	dimensions: List[str] = field(default_factory=list)

