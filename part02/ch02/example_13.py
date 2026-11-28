# HNSW 인덱스의 거리 계산 방식을 코사인으로 지정
vectorstore = Chroma(
    collection_name="large_docs",
    embedding_function=embeddings,
    collection_configuration={"hnsw": {"space": "cosine"}}  # 거리 메트릭
)
