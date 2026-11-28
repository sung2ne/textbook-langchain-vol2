# RAG 에이전트 (Ch 01의 retriever와 위 블록의 llm·search·calculator를 이어서 사용)
@tool
def search_docs(query: str) -> str:
    """저장된 문서에서 질문과 관련된 내용을 찾습니다."""
    docs = retriever.invoke(query)
    return "\n\n".join(doc.page_content for doc in docs)

rag_agent = create_agent(
    llm,
    tools=[search_docs, search, calculator],
    system_prompt="문서 내용이 필요하면 search_docs 도구로 찾은 뒤 답하세요.",
)

result = rag_agent.invoke({"messages": [("user", "RAG가 무엇의 약자야?")]})
print(result["messages"][-1].content)
