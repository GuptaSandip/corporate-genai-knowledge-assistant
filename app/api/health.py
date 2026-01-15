from fastapi import APIRouter
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


@router.get("/health")
def health_check():
    logger.info("Health check endpoint called")
    return {
        "status": "ok",
        "service": "Corporate GenAI Assistant"
    }
