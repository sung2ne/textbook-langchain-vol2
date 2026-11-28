# 이 장의 예제가 읽을 샘플 파일 만들기
import csv
import json
from pathlib import Path

for folder in ["documents", "pdf_documents", "data", "docs", "my_documents"]:
    Path(folder).mkdir(exist_ok=True)

Path("documents/guide.txt").write_text("LangChain 사용 안내\n\nLangChain은 LLM 애플리케이션을 만드는 프레임워크입니다.", encoding="utf-8")
Path("documents/faq.txt").write_text("자주 묻는 질문\n\n설치는 pip로 합니다.", encoding="utf-8")
Path("documents/intro.md").write_text("# 소개\n\n마크다운 문서입니다.", encoding="utf-8")
Path("docs/README.md").write_text("# 프로젝트 소개\n\n이 프로젝트는 RAG 예제입니다.", encoding="utf-8")
Path("my_documents/a.txt").write_text("첫 번째 문서", encoding="utf-8")
Path("my_documents/b.txt").write_text("두 번째 문서입니다", encoding="utf-8")
Path("large_file.txt").write_text("".join(f"{i}번째 줄입니다.\n" for i in range(1, 1201)), encoding="utf-8")

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_name", "price", "description"])
    writer.writerow(["노트북", "1200000", "가벼운 업무용 노트북"])
    writer.writerow(["마우스", "30000", "무선 마우스"])

articles = {"articles": [
    {"title": "RAG 입문", "body": "RAG는 검색 증강 생성입니다.", "author": "김"},
    {"title": "벡터 DB", "body": "벡터 DB는 임베딩을 저장합니다.", "author": "이"},
]}
Path("data/articles.json").write_text(json.dumps(articles, ensure_ascii=False), encoding="utf-8")
