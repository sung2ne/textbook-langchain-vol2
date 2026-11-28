from langchain_text_splitters import Language

# 지원 언어 목록
print([lang.value for lang in Language])
# ['cpp', 'go', 'java', 'kotlin', 'js', 'ts', 'php', 'proto', 'python', ...]
# (langchain-text-splitters 1.2.0 기준 28개)
