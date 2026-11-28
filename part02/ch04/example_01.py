from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

embeddings = OllamaEmbeddings(model="nomic-embed-text")

documents = [
    Document(page_content="파이썬 프로그래밍", metadata={"topic": "python"}),
    Document(page_content="LangChain 프레임워크", metadata={"topic": "langchain"}),
]

# 메모리 모드 (서버 없이 실행)
vectorstore = QdrantVectorStore.from_documents(
    documents,
    embeddings,
    location=":memory:",
    collection_name="test"
)

# 서버 모드 (위 docker 명령으로 Qdrant 서버를 띄운 뒤)
vectorstore = QdrantVectorStore.from_documents(
    documents,
    embeddings,
    url="http://localhost:6333",
    collection_name="my_docs"
)

# 검색
results = vectorstore.similarity_search("AI 도구", k=2)
