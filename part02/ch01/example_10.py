from chromadb.utils import embedding_functions

# Chroma에 들어 있는 Ollama 임베딩 함수
ollama_ef = embedding_functions.OllamaEmbeddingFunction(
    url="http://localhost:11434",
    model_name="nomic-embed-text"
)

# 사용
collection = client.get_or_create_collection(
    name="ollama_collection",
    embedding_function=ollama_ef
)
