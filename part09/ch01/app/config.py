from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    """Docker 환경 지원 설정"""

    model_config = SettingsConfigDict(env_file=".env")

    # 앱 설정
    app_name: str = "Tech Docs Q&A"
    debug: bool = False
    log_level: str = "INFO"

    # Ollama 설정 (Docker에서는 서비스 이름 사용)
    # OLLAMA_HOST 환경 변수는 langchain-ollama가 쓰는 ollama 클라이언트가 직접 읽는다
    ollama_host: str = "http://localhost:11434"
    llm_model: str = "llama3.2"
    embedding_model: str = "nomic-embed-text"

    # 경로 설정 (컨테이너의 WORKDIR이 /app이라 ./data는 /app/data가 된다)
    data_dir: Path = Path("./data")
    vectorstore_dir: Path = Path("./data/vectorstore")
    uploads_dir: Path = Path("./data/uploads")

    # RAG 설정
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 5

    # API 설정 (main.py의 uvicorn.run()이 쓴다)
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # 디렉토리 생성
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.vectorstore_dir.mkdir(parents=True, exist_ok=True)
        self.uploads_dir.mkdir(parents=True, exist_ok=True)


settings = Settings()
