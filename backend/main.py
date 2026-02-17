from fastapi import FastAPI
from backend.routes import perguntas, upload
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(perguntas.router, prefix="/api", tags=["Perguntas"])
app.include_router(upload.router, prefix="/api", tags=["Upload"])
