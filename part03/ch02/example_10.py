from langchain_experimental.text_splitter import SemanticChunker
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 의미가 변하는 지점에서 분할
splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=90
)

chunks = splitter.split_text(text)
# 앞의 text는 2개로 나뉜다 (nomic-embed-text, 실행 결과)
# 1: "파이썬은 1991년에 만들어진 프로그래밍 언어입니다. 파이썬의 특징은 간결한 문법입니다."
# 2: "들여쓰기로 코드 블록을 구분합니다. 파이썬은 데이터 분석, 웹 개발, 인공지능 등 다양한 분야에서 사용됩니다."
