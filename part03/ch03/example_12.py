from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_core.stores import InMemoryStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 자식 청크를 담을 벡터 저장소 (앞의 vectorstore와 따로 둔다)
child_vectorstore = Chroma(
    collection_name="child_chunks",
    embedding_function=embeddings
)

# 문서 저장소 (부모 청크를 담는다)
docstore = InMemoryStore()

# 분할기
child_splitter = RecursiveCharacterTextSplitter(chunk_size=200)
parent_splitter = RecursiveCharacterTextSplitter(chunk_size=1000)

retriever = ParentDocumentRetriever(
    vectorstore=child_vectorstore,
    docstore=docstore,
    child_splitter=child_splitter,
    parent_splitter=parent_splitter
)

# 문서 추가
retriever.add_documents(documents)

# 검색: 작은 청크로 매칭 → 큰 청크 반환
results = retriever.invoke("파이썬 설치")
