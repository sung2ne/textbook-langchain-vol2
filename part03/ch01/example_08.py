from langchain_community.document_loaders import CSVLoader

# 기본 로딩 (각 행이 하나의 문서)
loader = CSVLoader("./data/products.csv")
documents = loader.load()

# product_name 열의 값을 출처(metadata['source'])로 쓴다
loader = CSVLoader(
    "./data/products.csv",
    source_column="product_name",
    csv_args={"delimiter": ","}
)
documents = loader.load()

print(f"총 {len(documents)}개 문서")
