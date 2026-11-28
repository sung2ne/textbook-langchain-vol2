from typing import Dict
from fastapi import APIRouter, Depends
from app.config import settings
from app.api.dependencies import get_pipeline, get_documents
from app.services.pipeline_service import RAGPipeline
from app.models.schemas import HealthResponse, StatsResponse, DocumentInfo

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check(
    pipeline: RAGPipeline = Depends(get_pipeline),
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """헬스 체크"""
    embedding_service = pipeline.rag_service.embedding_service

    return HealthResponse(
        status="healthy",
        vectorstore_ready=embedding_service.vectorstore is not None,
        document_count=len(documents)
    )


@router.get("/stats", response_model=StatsResponse)
def get_stats(
    pipeline: RAGPipeline = Depends(get_pipeline),
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """시스템 통계"""
    files = settings.vectorstore_dir.rglob("*")
    size_bytes = sum(f.stat().st_size for f in files if f.is_file())

    return StatsResponse(
        document_count=len(documents),
        chunk_count=pipeline.rag_service.get_stats()["chunk_count"],
        vectorstore_size_mb=size_bytes / (1024 * 1024)
    )


@router.post("/reset")
def reset_system(
    pipeline: RAGPipeline = Depends(get_pipeline),
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """시스템 초기화

    모든 문서와 벡터 저장소를 삭제합니다.
    """
    pipeline.reset()
    documents.clear()

    return {"status": "reset", "message": "시스템이 초기화되었습니다."}
