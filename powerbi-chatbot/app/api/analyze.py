from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.analyzer import PowerBIAnalyzer
from app.core.state import chat_service


router = APIRouter()


@router.post("/")
async def analyze_report(file: UploadFile = File(...)):
	if not file.filename.endswith(".zip"):
		raise HTTPException(status_code=400, detail="Please upload a zipped PBIP folder (.zip)")
	analyzer = PowerBIAnalyzer()
	result = await analyzer.analyze_upload(file)
	conversation_id = chat_service.memory.start()
	chat_service.register_model(conversation_id, result["model"])
	return {
		"conversation_id": conversation_id,
		"summary": result["summary"],
		"pages": len(result["model"].get("pages", [])),
		"title": result["model"].get("title"),
	}

