import pytest
from unittest.mock import patch


class TestRAGPipeline:
    """RAG 파이프라인 테스트"""

    @pytest.fixture
    def pipeline(self, mock_settings):
        """파이프라인 인스턴스 (벡터 저장소는 임시 디렉토리)"""
        from app.services.pipeline_service import RAGPipeline, PipelineConfig

        config = PipelineConfig(use_cache=False)
        return RAGPipeline(config)

    def test_ingest_text(self, pipeline, temp_dir):
        """텍스트 수집 테스트"""
        from pathlib import Path

        # 파일 생성
        file_path = Path(temp_dir) / "test.txt"
        file_path.write_text("테스트 문서 내용입니다.", encoding="utf-8")

        result = pipeline.ingest(str(file_path))

        assert result["success"] == True
        assert result["chunks"] > 0

    def test_ingest_bytes(self, pipeline):
        """바이트 수집 테스트"""
        content = "바이트로 전달된 내용".encode("utf-8")

        result = pipeline.ingest_bytes(content, "test.txt")

        assert result["success"] == True

    @patch("app.services.chain_service.OllamaLLM")
    def test_query(self, mock_llm, mock_settings, sample_text):
        """질의 테스트 (LLM만 모의 객체로 바꾼다)"""
        from app.services.pipeline_service import RAGPipeline, PipelineConfig

        # 모의 설정: 파이프라인을 만들기 전에 patch가 걸려 있어야 한다
        mock_llm.return_value.invoke.return_value = "모의 답변입니다."
        pipeline = RAGPipeline(PipelineConfig(use_cache=False))

        # 문서 추가 (임베딩은 실제 Ollama 모델을 쓴다)
        pipeline.ingest_bytes(sample_text.encode(), "test.txt")

        # 질의
        response = pipeline.query("LangChain이란?", k=3)

        assert response.answer == "모의 답변입니다."
        assert isinstance(response.latency_ms, float)


class TestBatchPipeline:
    """배치 파이프라인 테스트"""

    @pytest.fixture
    def batch_pipeline(self, mock_settings):
        """배치 파이프라인"""
        from app.services.pipeline_service import BatchPipeline
        return BatchPipeline()

    def test_ingest_directory(self, batch_pipeline, temp_dir):
        """디렉토리 수집"""
        from pathlib import Path

        # 파일 생성
        (Path(temp_dir) / "doc1.txt").write_text("문서 1", encoding="utf-8")
        (Path(temp_dir) / "doc2.txt").write_text("문서 2", encoding="utf-8")
        (Path(temp_dir) / "image.jpg").touch()  # 지원 안 함

        results = batch_pipeline.ingest_directory(temp_dir)

        # txt 파일만 수집
        success_count = sum(1 for r in results if r["success"])
        assert success_count == 2
