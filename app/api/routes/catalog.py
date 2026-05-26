"""
Rotas do catálogo
"""

from fastapi import APIRouter

router = APIRouter(prefix="/catalog", tags=["catalog"])


@router.get("/rules")
async def get_rules():
    """Obter todas as regras de conformidade."""
    # Implementação futura
    return {"message": "Get catalog rules - Coming soon"}


@router.post("/reload")
async def reload_catalog():
    """Recarregar catálogo de regras."""
    # Implementação futura
    return {"message": "Reload catalog - Coming soon"}
