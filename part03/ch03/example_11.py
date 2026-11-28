from langchain_classic.retrievers.self_query.base import SelfQueryRetriever
from langchain_classic.chains.query_constructor.base import AttributeInfo
from langchain_community.query_constructors.chroma import ChromaTranslator
from langchain_ollama import OllamaLLM

# 메타데이터 스키마 정의
metadata_field_info = [
    AttributeInfo(
        name="category",
        description="문서 카테고리 (tutorial, reference, blog)",
        type="string"
    ),
    AttributeInfo(
        name="year",
        description="작성 연도",
        type="integer"
    ),
]

llm = OllamaLLM(model="llama3.2")

# SelfQueryRetriever 생성
retriever = SelfQueryRetriever.from_llm(
    llm=llm,
    vectorstore=vectorstore,  # category·year 메타데이터가 있는 문서를 담은 Chroma
    document_contents="프로그래밍 관련 문서",
    metadata_field_info=metadata_field_info,
    structured_query_translator=ChromaTranslator()  # 필터를 Chroma 문법으로 바꾼다
)

# "2023년에 작성된 튜토리얼 찾아줘"
# → 예를 들어 filter={"$and": [{"category": {"$eq": "tutorial"}}, {"year": {"$eq": 2023}}]} 적용
results = retriever.invoke("2023년에 작성된 튜토리얼")
