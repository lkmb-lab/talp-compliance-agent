"""
Rotas de compliance
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.graph import run_compliance_graph
from app.schemas.models import (
    ComplianceAnalysisRequest,
    ComplianceAnalysisResponse,
)
from app.services.file_loader import FileLoader
from app.services.invest_result_adapter import InvestResultAdapter

router = APIRouter(prefix="/api/v1/compliance", tags=["compliance"])


class AnalyzeFileRequest(BaseModel):
    """Requisição para análise de arquivo."""

    file_path: str


@router.post("/analyze", response_model=ComplianceAnalysisResponse)
async def analyze_compliance(request: ComplianceAnalysisRequest) -> ComplianceAnalysisResponse:
    """
    Analisar conformidade de um investimento.

    Recebe ComplianceAnalysisRequest, executa run_compliance_graph e retorna ComplianceAnalysisResponse.

    Args:
        request: Requisição de análise de conformidade

    Returns:
        ComplianceAnalysisResponse com resultados da análise

    Raises:
        HTTPException: Se houver erro na análise
    """
    try:
        response = run_compliance_graph(request)
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise: {str(e)}")


@router.post("/analyze-file", response_model=ComplianceAnalysisResponse)
async def analyze_compliance_file(
    request: AnalyzeFileRequest,
) -> ComplianceAnalysisResponse:
    """
    Analisar conformidade a partir de um arquivo JSON local.

    Recebe caminho do arquivo, carrega o JSON, converte para ComplianceAnalysisRequest
    e executa run_compliance_graph.

    Args:
        request: Requisição contendo file_path

    Returns:
        ComplianceAnalysisResponse com resultados da análise

    Raises:
        HTTPException: Se houver erro ao carregar ou analisar o arquivo
    """
    try:
        # Carregar arquivo JSON
        invest_result_data = FileLoader.load_json(request.file_path)

        # Converter para InvestResult
        from app.schemas.models import InvestCriterionResult, InvestResult

        criteria = [
            InvestCriterionResult(**c) for c in invest_result_data.get("criteria_results", [])
        ]

        invest_result = InvestResult(
            investment_id=invest_result_data.get("investment_id", ""),
            status=invest_result_data.get("status", "unknown"),
            criteria_results=criteria,
            summary=invest_result_data.get("summary", ""),
            metadata=invest_result_data.get("metadata", {}),
        )

        # Criar ComplianceAnalysisRequest
        analysis_request = ComplianceAnalysisRequest(
            investment_id=invest_result.investment_id,
            invest_result=invest_result,
        )

        # Executar análise
        response = run_compliance_graph(analysis_request)
        return response

    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=f"Arquivo não encontrado: {str(e)}")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Erro ao processar arquivo: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise: {str(e)}")
