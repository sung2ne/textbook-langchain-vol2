from abc import ABC, abstractmethod
from typing import List
from langchain_core.documents import Document


class BaseRetriever(ABC):
    def invoke(self, query: str) -> List[Document]:
        """질문에 관련된 문서 반환 (모든 Retriever 공통)"""
        return self._get_relevant_documents(query)

    @abstractmethod
    def _get_relevant_documents(self, query: str) -> List[Document]:
        """각 Retriever가 검색 방법을 구현"""
