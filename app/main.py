from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.core.config import settings
from app.api.documents import router as document_router

app = FastAPI(
    title=settings.app_name,
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(document_router)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
