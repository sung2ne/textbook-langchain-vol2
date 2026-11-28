from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from app.api.dependencies import get_pipeline
from app.services.pipeline_service import RAGPipeline
from app.models.schemas import (
    QueryRequest,
    QueryResponse,
    SearchRequest,
    SearchResponse
)
import json

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query(
    request: QueryRequest,
    pipeline: RAGPipeline = Depends(get_pipeline)
):
    """질의응답"""
    return pipeline.query(request.question, request.k)


@router.get("/stream")
def stream_query(
    question: str,
    k: int = 5,
    pipeline: RAGPipeline = Depends(get_pipeline)
):
    """스트리밍 질의"""
    def generate():
        for chunk in pipeline.stream_query(question, k):
            yield f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )


@router.post("/search", response_model=SearchResponse)
def search(
    request: SearchRequest,
    pipeline: RAGPipeline = Depends(get_pipeline)
):
    """검색 (답변 생성 없이)"""
    results = pipeline.rag_service.search(request.query, request.k)
    return SearchResponse(
        results=results,
        total=len(results)
    )
