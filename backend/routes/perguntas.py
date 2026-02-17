from fastapi import APIRouter
from backend.models.schemas import PerguntaRequest
from backend.services.rag_service import responder_pergunta

router = APIRouter()

@router.post("/perguntar")
def perguntar(request: PerguntaRequest):
    resposta = responder_pergunta(request.pergunta)
    return {"resposta": resposta}
