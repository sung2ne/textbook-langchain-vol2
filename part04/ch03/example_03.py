from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_cohere import CohereRerank
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
import os

os.environ["COHERE_API_KEY"] = "your_api_key"

# 기본 retriever
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma.from_documents(
    documents, embeddings,
    collection_name="cohere_rerank"  # 다른 예제의 기본 컬렉션과 섞이지 않게
)
base_retriever = vectorstore.as_retriever(search_kwargs={"k": 10})

# Cohere 리랭커 (model은 반드시 지정)
compressor = CohereRerank(model="rerank-v5.0-fast", top_n=3)

# 압축 retriever (리랭킹 적용)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=base_retriever
)

# 검색 (리랭킹 포함)
results = compression_retriever.invoke("질문")
