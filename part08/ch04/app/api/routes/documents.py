from typing import Dict
from datetime import datetime
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from app.api.dependencies import get_pipeline, get_documents
from app.services.pipeline_service import RAGPipeline
from app.services.loader_service import LoaderService
from app.models.document import Document
from app.models.schemas import (
    DocumentUploadResponse,
    DocumentListResponse,
    DocumentInfo
)

router = APIRouter()


@router.post("/upload", response_model=DocumentUploadResponse)
def upload_document(
    file: UploadFile = File(...),
    pipeline: RAGPipeline = Depends(get_pipeline),
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """문서 업로드 (LoaderService가 읽는 형식)"""
    ext = Path(file.filename).suffix.lower()
    if ext not in LoaderService.SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"지원하지 않는 파일 형식입니다. 허용: {sorted(LoaderService.SUPPORTED_EXTENSIONS)}"
        )

    # 파일 크기 제한 (10MB)
    content = file.file.read()
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="파일 크기가 10MB를 초과합니다."
        )

    result = pipeline.ingest_bytes(content, file.filename)
    if not result["success"]:
        raise HTTPException(status_code=500, detail=result["error"])

    doc_id = Document.create_id(file.filename)
    documents[doc_id] = DocumentInfo(
        id=doc_id,
        filename=file.filename,
        chunks=result["chunks"],
        uploaded_at=datetime.now(),
        size_bytes=len(content)
    )

    return DocumentUploadResponse(
        id=doc_id,
        filename=file.filename,
        chunks=result["chunks"],
        status="success"
    )


@router.get("", response_model=DocumentListResponse)
def list_documents(
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """문서 목록 조회"""
    return DocumentListResponse(
        documents=list(documents.values()),
        total=len(documents)
    )


@router.get("/{document_id}", response_model=DocumentInfo)
def get_document(
    document_id: str,
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """문서 상세 조회"""
    if document_id not in documents:
        raise HTTPException(status_code=404, detail="문서를 찾을 수 없습니다.")

    return documents[document_id]


@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    pipeline: RAGPipeline = Depends(get_pipeline),
    documents: Dict[str, DocumentInfo] = Depends(get_documents)
):
    """문서 삭제"""
    doc = documents.pop(document_id, None)
    if doc is None:
        raise HTTPException(status_code=404, detail="문서를 찾을 수 없습니다.")

    # 업로드한 문서는 파일 이름이 source다
    pipeline.delete(doc.filename)

    return {"status": "deleted", "document_id": document_id}
