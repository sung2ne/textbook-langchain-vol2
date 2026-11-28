from fastapi import APIRouter, Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from app.api.dependencies import get_documents, get_pipeline
from app.utils.metrics import CHUNK_COUNT, DOCUMENT_COUNT

router = APIRouter()


@router.get("/metrics")
def metrics():
    """Prometheus 메트릭"""
    # 게이지는 값을 넣어야 바뀐다. Prometheus가 긁어 갈 때마다 지금 값으로 채운다
    DOCUMENT_COUNT.set(len(get_documents()))
    CHUNK_COUNT.set(get_pipeline().rag_service.get_stats()["chunk_count"])

    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


# main.py에 추가 (Prometheus 설정의 metrics_path가 /api/metrics)
# from app.api.routes import metrics
# app.include_router(metrics.router, prefix="/api", tags=["시스템"])
