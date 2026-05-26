"""
Schemas de requisição e resposta
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Schema para resposta de health check."""

    status: str
    service: str
    version: str


class ComplianceRequest(BaseModel):
    """Schema para requisição de análise de conformidade."""

    investment_id: str
    invest_result: dict


class ComplianceResponse(BaseModel):
    """Schema para resposta de análise de conformidade."""

    analysis_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
