from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    """애플리케이션 설정"""

    # 앱 설정
    app_name: str = "Tech Docs Q&A"
    debug: bool = False

    # 모델 설정
    llm_model: str = "llama3.2"
    embedding_model: str = "nomic-embed-text"

    # RAG 설정
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 5

    # 경로 설정
    data_dir: Path = Path("./data")
    vectorstore_dir: Path = Path("./data/vectorstore")
    uploads_dir: Path = Path("./data/uploads")

    # API 설정
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # .env 파일에서 같은 이름(대소문자 무시)의 값을 읽는다
    model_config = SettingsConfigDict(env_file=".env")


# 설정 인스턴스
settings = Settings()

# 디렉토리 생성
settings.data_dir.mkdir(exist_ok=True)
settings.vectorstore_dir.mkdir(exist_ok=True)
settings.uploads_dir.mkdir(exist_ok=True)
