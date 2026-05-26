"""
TALP Compliance Agent - Aplicação principal FastAPI
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importar rotas
from app.api.routes import health, compliance

# Criar aplicação FastAPI
app = FastAPI(
    title="TALP Compliance Agent API",
    description="Agente de análise de conformidade regulatória",
    version="0.1.0",
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(health.router, tags=["health"])
app.include_router(health.api_v1_router, tags=["health"])
app.include_router(compliance.router, tags=["compliance"])


@app.on_event("startup")
async def startup_event():
    """Executado ao iniciar a aplicação."""
    print("🚀 TALP Compliance Agent iniciado")


@app.on_event("shutdown")
async def shutdown_event():
    """Executado ao desligar a aplicação."""
    print("🛑 TALP Compliance Agent desligado")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
