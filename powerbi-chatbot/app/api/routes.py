from fastapi import APIRouter
from .analyze import router as analyze_router
from .chat import router as chat_router


router = APIRouter()
router.include_router(analyze_router, prefix="/analyze", tags=["analyze"])
router.include_router(chat_router, prefix="/chat", tags=["chat"])

