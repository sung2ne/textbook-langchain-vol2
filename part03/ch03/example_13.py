from langchain_core.retrievers import BaseRetriever
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStore
from typing import List


class CustomRetriever(BaseRetriever):
    """커스텀 Retriever"""

    vectorstore: VectorStore
    k: int = 5
    min_score: float = 0.5

    def _get_relevant_documents(self, query: str) -> List[Document]:
        """관련 문서 검색"""
        # 점수와 함께 검색
        results = self.vectorstore.similarity_search_with_relevance_scores(
            query,
            k=self.k * 2  # 필터링을 위해 더 많이 검색
        )

        # 점수 필터링
        filtered = [
            doc for doc, score in results
            if score >= self.min_score
        ]

        return filtered[:self.k]


# 사용
retriever = CustomRetriever(
    vectorstore=vectorstore,
    k=5,
    min_score=0.5
)

results = retriever.invoke("AI 도구")
# 실행 결과: 벡터 DB(0.57)·RAG(0.56)·파이썬(0.53) 문서 3개, LangChain 문서(0.41)는 걸러진다
