import weaviate
from langchain_weaviate import WeaviateVectorStore
from langchain_ollama import OllamaEmbeddings

# 클라이언트 연결 (localhost의 8080·50051 포트)
client = weaviate.connect_to_local()

embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 벡터 저장소 생성
vectorstore = WeaviateVectorStore.from_texts(
    texts=["문서 1", "문서 2"],
    embedding=embeddings,
    client=client,
    index_name="Documents"
)

# 검색
results = vectorstore.similarity_search("검색어")

# 연결 닫기
client.close()
