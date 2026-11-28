# 출발점으로 쓸 만한 설정
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50  # 10% 오버랩
)
