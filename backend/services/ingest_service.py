import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from fastapi import UploadFile



CAMINHO_DB = "db"

PASTA_TEMP = "temp_pdfs"  # pasta temporária para uploads

# cria a pasta se não existir
os.makedirs(PASTA_TEMP, exist_ok=True)

def processar_pdf_usuario(file: UploadFile):

    caminho_pdf = os.path.join(PASTA_TEMP, file.filename)
    with open(caminho_pdf, "wb") as f:
        f.write(file.file.read())

    documentos = PyPDFDirectoryLoader(PASTA_TEMP).load()

    separador_documentos = RecursiveCharacterTextSplitter(chunk_size=2000,
                                                          chunk_overlap=500,
                                                          length_function=len,
                                                          add_start_index=True
                                                          )
    chunks = separador_documentos.split_documents(documentos)

    db = Chroma(
        persist_directory=CAMINHO_DB,
        embedding_function=OllamaEmbeddings(model="llama3")
    )
    db.add_documents(chunks)

    os.remove(caminho_pdf)

    
    return {"mensagem": f"{file.filename} processado com sucesso!"}