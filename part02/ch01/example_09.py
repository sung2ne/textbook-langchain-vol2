import chromadb
from chromadb.utils import embedding_functions

# Sentence Transformers 임베딩
sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# 컬렉션에 적용 (디스크에 남는 컬렉션이므로 다시 실행해도 되게 get_or_create 사용)
collection = client.get_or_create_collection(
    name="custom_embeddings",
    embedding_function=sentence_transformer_ef
)
