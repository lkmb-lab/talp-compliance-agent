"""
Rotas de compliance
"""

from fastapi import APIRouter

router = APIRouter(prefix="/compliance", tags=["compliance"])


@router.post("/analyze")
async def analyze_compliance():
    """Analisar conformidade de um investimento."""
    # Implementação futura
    return {"message": "Compliance analysis - Coming soon"}
