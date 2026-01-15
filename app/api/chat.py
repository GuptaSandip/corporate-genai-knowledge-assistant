from fastapi import APIRouter
from pydantic import BaseModel

from app.services.llm_service import llm_service
from app.prompts.system_prompts import CORPORATE_SYSTEM_PROMPT

from app.services.rag_service import RAGService
from app.services.vector_store_instance import vector_store


rag_service = RAGService(vector_store)


router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    message: str


# Basic guardrails for restricted topics
BLOCKED_KEYWORDS = [
    "medical advice",
    "legal advice",
    "financial advice",
]


@router.post("/")
def chat(request: ChatRequest):
    user_message = request.message.lower()

    # Guardrail check
    for keyword in BLOCKED_KEYWORDS:
        if keyword in user_message:
            return {
                "response": (
                    "I’m not allowed to provide advice on this topic. "
                    "Please consult a qualified professional."
                )
            }

    response = llm_service.generate_response(
        system_prompt=CORPORATE_SYSTEM_PROMPT,
        user_prompt=request.message,
    )

    return {"response": response}

@router.post("/rag")
def rag_chat(request: ChatRequest):
    response = rag_service.answer_query(request.message)
    return {"response": response}
