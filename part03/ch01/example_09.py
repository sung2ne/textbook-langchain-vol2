from langchain_community.document_loaders import JSONLoader


# jq 스키마로 기사 목록을 고르고, 각 기사의 body를 내용으로 쓴다
loader = JSONLoader(
    file_path="./data/articles.json",
    jq_schema=".articles[]",
    content_key="body"
)
documents = loader.load()
