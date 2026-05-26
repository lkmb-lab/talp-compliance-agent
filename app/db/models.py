"""
Modelos do banco de dados
"""

from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func

from app.db.base import Base


class ComplianceAnalysis(Base):
    """Modelo para análise de conformidade."""

    __tablename__ = "compliance_analysis"

    id = Column(Integer, primary_key=True, index=True)
    investment_id = Column(String, index=True)
    status = Column(String, default="pending")
    result = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class AuditLog(Base):
    """Modelo para log de auditoria."""

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String)
    analysis_id = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
