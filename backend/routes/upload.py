from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.services.ingest_service import processar_pdf_usuario

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Apenas arquivos PDF são aceitos")
    try:
        processar_pdf_usuario(file)
        return{ "mensagem": f"Arquivo {file.filename} processado com sucesso!" }
    except Exception as e: 
        raise HTTPException(status_code=500, detail=str(e))