from functools import lru_cache


class CachedRAG(RAGSystem):
    @lru_cache(maxsize=100)
    def _cached_search(self, query):
        return tuple(self.search(query, k=3))

    def ask(self, question):
        # 같은 질문의 검색 결과는 캐시에서 꺼낸다
        docs = self._cached_search(question)
        context = "\n\n".join(doc.page_content for doc in docs)
        answer = self.llm.invoke(self.prompt.format(context=context, question=question))
        return {"answer": answer, "sources": [doc.metadata for doc in docs]}
