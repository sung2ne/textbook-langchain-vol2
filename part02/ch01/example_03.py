# 앞 블록에서 지운 컬렉션을 다시 만든다
collection = client.get_or_create_collection("documents")

# 기본 추가
collection.add(
    documents=["첫 번째 문서", "두 번째 문서"],
    ids=["id1", "id2"]
)

# 메타데이터와 함께 추가
collection.add(
    documents=["Python 튜토리얼", "JavaScript 가이드"],
    metadatas=[
        {"category": "programming", "lang": "python"},
        {"category": "programming", "lang": "javascript"}
    ],
    ids=["python_doc", "js_doc"]
)

# 임베딩 직접 제공
collection.add(
    documents=["문서 내용"],
    embeddings=[[0.1] * 384],  # 직접 계산한 벡터(컬렉션의 다른 벡터와 같은 384차원)
    ids=["custom_embed"]
)
