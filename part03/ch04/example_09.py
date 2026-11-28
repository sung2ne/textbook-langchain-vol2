from langchain_core.runnables import RunnableParallel

# 검색 결과(context)와 질문을 받아 answer를 덧붙인다
rag_chain_with_sources = RunnableParallel(
    {"context": retriever, "question": RunnablePassthrough()}
).assign(
    answer=(
        RunnablePassthrough.assign(context=lambda x: format_docs(x["context"]))
        | prompt
        | llm
        | StrOutputParser()
    )
)

result = rag_chain_with_sources.invoke("RAG가 뭐야?")
print("답변:", result["answer"])
for doc in result["context"]:
    print(f"- {doc.page_content[:50]}...")
