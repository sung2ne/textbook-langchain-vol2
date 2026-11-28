from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaLLM
from langchain_core.documents import Document
from typing import List, Dict
import re


class TechDocMultimodalRAG:
    """기술 문서 멀티모달 RAG"""

    def __init__(self):
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
        self.llm = OllamaLLM(model="llama3.2")
        self.vectorstore = None
        self.code_blocks: List[Dict] = []
        self.diagrams: List[Dict] = []

    def add_markdown(self, content: str, source: str):
        """마크다운 문서 추가"""
        documents = []

        # 코드 블록 추출
        code_pattern = r'```(\w+)?\n(.*?)```'
        code_matches = re.findall(code_pattern, content, re.DOTALL)

        for i, (lang, code) in enumerate(code_matches):
            self.code_blocks.append({
                "language": lang or "text",
                "code": code.strip(),
                "source": source,
                "index": i
            })

            documents.append(Document(
                page_content=f"[{lang or 'code'}]\n{code.strip()}",
                metadata={
                    "source": source,
                    "type": "code",
                    "language": lang or "text",
                    "index": i
                }
            ))

        # 코드 블록 제거 후 텍스트 처리
        text_content = re.sub(code_pattern, "[CODE_BLOCK]", content, flags=re.DOTALL)

        # 섹션별 분할
        sections = self._split_by_headings(text_content)

        for section in sections:
            if section["content"].strip():
                documents.append(Document(
                    page_content=section["content"],
                    metadata={
                        "source": source,
                        "type": "text",
                        "section": section["title"]
                    }
                ))

        return documents

    def _split_by_headings(self, content: str) -> List[Dict]:
        """헤딩으로 분할"""
        sections = []
        current_title = "Introduction"
        current_content = []

        for line in content.split("\n"):
            heading_match = re.match(r'^(#{1,6})\s+(.+)$', line)

            if heading_match:
                if current_content:
                    sections.append({
                        "title": current_title,
                        "content": "\n".join(current_content)
                    })

                current_title = heading_match.group(2)
                current_content = []
            else:
                current_content.append(line)

        if current_content:
            sections.append({
                "title": current_title,
                "content": "\n".join(current_content)
            })

        return sections

    def add_diagram(self, image_path: str, description: str):
        """다이어그램 추가"""
        self.diagrams.append({
            "path": image_path,
            "description": description
        })

        return Document(
            page_content=f"[다이어그램]: {description}",
            metadata={
                "source": image_path,
                "type": "diagram"
            }
        )

    def build(self, documents: List[Document]):
        """인덱스 구축"""
        self.vectorstore = Chroma.from_documents(
            documents, self.embeddings, collection_name="tech_docs"
        )

    def query(self, question: str, k: int = 5) -> Dict:
        """질문"""
        if self.vectorstore is None:
            raise ValueError("인덱스가 구축되지 않았습니다.")

        # 질문 유형 분석
        is_code_question = any(
            kw in question.lower()
            for kw in ["코드", "구현", "함수", "클래스", "예제", "사용법"]
        )

        # 검색
        results = self.vectorstore.similarity_search(question, k=k)

        # 코드 질문이면 코드 우선
        if is_code_question:
            results = sorted(
                results,
                key=lambda x: 0 if x.metadata.get("type") == "code" else 1
            )

        # 컨텍스트 구성
        context_parts = []
        for doc in results:
            doc_type = doc.metadata.get("type", "text")

            if doc_type == "code":
                lang = doc.metadata.get("language", "")
                context_parts.append(f"```{lang}\n{doc.page_content}\n```")
            elif doc_type == "diagram":
                context_parts.append(f"[다이어그램 설명]: {doc.page_content}")
            else:
                context_parts.append(doc.page_content)

        context = "\n\n".join(context_parts)

        # 프롬프트
        prompt = f"""기술 문서의 정보를 바탕으로 질문에 답하세요.
코드 예제가 있다면 적절히 활용하세요.

문서 정보:
{context}

질문: {question}

답변:"""

        answer = self.llm.invoke(prompt)

        return {
            "answer": answer,
            "sources": [doc.metadata for doc in results],
            "code_sources": [
                doc.metadata for doc in results
                if doc.metadata.get("type") == "code"
            ]
        }


# 사용
tech_rag = TechDocMultimodalRAG()

# 마크다운 문서 추가
markdown_content = """
# LangChain 가이드

## 소개

LangChain은 LLM 애플리케이션 개발 프레임워크입니다.

## 설치

```bash
pip install langchain==1.5.2 langchain-ollama==1.2.0
```

## 사용법

```python
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3.2")
response = llm.invoke("안녕하세요")
print(response)
```

## 아키텍처

LangChain은 모듈식 구조를 가집니다.
"""

docs = tech_rag.add_markdown(markdown_content, "guide.md")

# 다이어그램 추가 (설명과 함께)
# diagram_doc = tech_rag.add_diagram(
#     "architecture.png",
#     "LangChain 아키텍처: LLM, 체인, 에이전트로 구성"
# )
# docs.append(diagram_doc)

# 인덱스 구축
tech_rag.build(docs)

# 질문
result = tech_rag.query("LangChain 설치 방법은?")
print(f"답변: {result['answer']}")
print(f"코드 출처: {len(result['code_sources'])}개")
