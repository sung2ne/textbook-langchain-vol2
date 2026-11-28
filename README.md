# 깊이 파는 LangChain과 생성형 AI 2권 - 실습 코드

[iBetter Books 교재](https://text.ibetter.kr/langchain-vol2)의 실습 코드 저장소입니다. 본문의 코드 블록을 그대로 모아 만들었습니다(2026-11-28 본문 기준).

임베딩, 벡터 데이터베이스, RAG(검색 증강 생성)를 활용한 생성형 AI 심화 과정으로, 문서 기반 QA 시스템부터 프로덕션 배포까지 단계별로 학습합니다.

## 사용 방법

각 브랜치에는 해당 챕터까지의 코드가 누적 적용되어 있습니다. 예제 파일은 `main` 브랜치가 아니라 장별 브랜치에 있으므로, 먼저 원하는 브랜치로 이동합니다.

```bash
# 저장소 클론
git clone https://github.com/sung2ne/textbook-langchain-vol2.git
cd textbook-langchain-vol2

# 원하는 챕터로 이동
git checkout part03/chapter-04   # PART 03의 04장까지 완성된 코드

# 가상환경 생성 및 활성화 (Python 3.12, Windows는 py -V:3.12 -m venv .venv)
python3.12 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 의존성 설치 (PART 00 Ch 03의 requirements.txt와 같은 판으로 고정되어 있습니다)
pip install -r requirements.txt

# 예제 실행 (브랜치 안의 partNN/chNN 폴더에 있습니다)
python part01/ch02/example_01.py
```

`requirements.txt`는 PART 00 Ch 03의 `requirements.txt`를 그대로 옮긴 것입니다(55개 패키지, 모두 `==`로 고정). 이 책은 Python 3.12로 코드를 검증했습니다. 일부 장에서만 쓰는 선택 패키지(예: PART 03 Ch 01의 `unstructured[md]`)는 그 장에서 따로 안내합니다.

## 폴더와 파일 규칙

| 무엇 | 어디에 |
|------|--------|
| 본문이 파일 이름을 붙이지 않은 파이썬 코드 블록 | `partNN/chNN/example_NN.py` (장 안에서 본문 순서대로 번호) |
| 본문이 이름을 붙인 파일 (`check_env.py`, `rag_service.py`, `main.py`, `rag_client/` 등) | 그 장 폴더에 같은 이름으로 |
| PART 08·09 기술 문서 Q&A 시스템(`tech-docs-qa/`) | 장 폴더마다 그 장까지의 프로젝트 파일 전체 (`part08/ch05/app/main.py`, `part09/ch01/docker/Dockerfile.api`) |

- 이 책의 예제는 같은 장의 앞 블록에서 만든 객체(`embeddings`, `vectorstore`, `llm`, `retriever` 등)를 이어서 쓰는 것이 많습니다. 그런 예제는 혼자 실행하면 `NameError`가 납니다. 본문처럼 같은 장의 앞 예제와 한 파일(또는 한 노트북 세션)에서 이어서 실행합니다.
- PART 07 Ch 01의 「스트리밍 출력」 블록은 본문 안내대로 「상태 관리」 블록(`example_01.py`) 끝에 이어 붙였습니다. PART 10 Ch 01은 본문 안내대로 장의 파이썬 블록을 모두 이어 붙여 `example_01.py` 하나로 두었습니다.
- 파일을 읽거나 쓰는 예제는 그 장 폴더로 이동해 실행합니다(예: `cd part03/ch01 && python example_01.py`). 본문이 내용을 싣지 않은 입력 파일(`document.pdf` 등)은 직접 준비합니다.
- PART 08·09 프로젝트는 그 장 폴더가 프로젝트 폴더(`tech-docs-qa/`)입니다. 백엔드는 `cd part08/ch05 && uvicorn app.main:app --reload`, 프론트엔드는 다른 터미널에서 `cd part08/ch05/frontend && streamlit run streamlit_app.py`(PART 08 Ch 04 「전체 실행」), 테스트는 `cd part08/ch05 && pytest tests/`로 실행합니다. `part08/ch01`은 본문처럼 서비스와 라우터가 아직 없어 서버가 뜨지 않습니다(Ch 02부터 실행됩니다).
- 본문 트리에 있지만 내용이 없는 `__init__.py`는 빈 파일로 넣었습니다. `.env`는 저장소에 넣지 않으므로 `.env.example`을 복사해 씁니다.
- 본문이 코드 블록 없이 문장이나 주석으로만 안내한 수정은 들어 있지 않습니다. PART 09 Ch 01의 `frontend/api_client.py` 마지막 줄(`API_URL` 읽기)과 PART 09 Ch 04의 `main.py`에 미들웨어·라우터 등록이 그렇습니다. 본문대로 직접 고칩니다.
- PART 09 Ch 03(CI/CD 파이프라인)은 브랜치가 없어 그 장의 워크플로 파일(`.github/workflows/ci.yml` 등)은 저장소에 없습니다. 본문에서 복사해 씁니다.

## 브랜치 목록

총 **41개** 브랜치가 PART 00부터 PART 10까지 챕터별로 제공됩니다. PART 00 Ch 04(실습 코드 저장소)·Ch 05(업데이트 현황), PART 09 Ch 03(CI/CD 파이프라인), PART 10 Ch 03(학습 로드맵)은 브랜치가 없습니다.

### PART 00. 2권 시작

| 브랜치 | 내용 |
|--------|------|
| `part00/chapter-01` | 1권 복습 |
| `part00/chapter-02` | RAG란 무엇인가 |
| `part00/chapter-03` | 2권 환경 설정 |

### PART 01. 임베딩의 세계

| 브랜치 | 내용 |
|--------|------|
| `part01/chapter-01` | 임베딩이란 |
| `part01/chapter-02` | 유사도 계산 |
| `part01/chapter-03` | 임베딩 모델 비교 |
| `part01/chapter-04` | LangChain에서 임베딩 활용 |

### PART 02. 벡터 데이터베이스

| 브랜치 | 내용 |
|--------|------|
| `part02/chapter-01` | ChromaDB 시작하기 |
| `part02/chapter-02` | LangChain과 ChromaDB |
| `part02/chapter-03` | FAISS 벡터 검색 |
| `part02/chapter-04` | 벡터 DB 비교와 선택 |

### PART 03. RAG 기초

| 브랜치 | 내용 |
|--------|------|
| `part03/chapter-01` | 문서 로딩 |
| `part03/chapter-02` | 문서 분할 |
| `part03/chapter-03` | Retriever 활용 |
| `part03/chapter-04` | RetrievalQA 체인 |

### PART 04. 검색 최적화

| 브랜치 | 내용 |
|--------|------|
| `part04/chapter-01` | 쿼리 변환 |
| `part04/chapter-02` | 하이브리드 검색 |
| `part04/chapter-03` | 리랭킹 |
| `part04/chapter-04` | 검색 파이프라인 설계 |

### PART 05. 문서 처리 고급

| 브랜치 | 내용 |
|--------|------|
| `part05/chapter-01` | 메타데이터 활용 |
| `part05/chapter-02` | 계층적 청킹 |
| `part05/chapter-03` | 표와 이미지 처리 |
| `part05/chapter-04` | 멀티모달 RAG |

### PART 06. 평가와 개선

| 브랜치 | 내용 |
|--------|------|
| `part06/chapter-01` | RAG 평가 지표 |
| `part06/chapter-02` | 테스트셋 구축 |
| `part06/chapter-03` | 자동화된 평가 |
| `part06/chapter-04` | 개선 전략 |

### PART 07. 웹 인터페이스 고급

| 브랜치 | 내용 |
|--------|------|
| `part07/chapter-01` | Streamlit 고급 기능 |
| `part07/chapter-02` | FastAPI 백엔드 |
| `part07/chapter-03` | 프론트엔드 분리 |
| `part07/chapter-04` | 실시간 스트리밍 |

### PART 08. 두 번째 프로젝트

| 브랜치 | 내용 |
|--------|------|
| `part08/chapter-01` | 프로젝트 구조 설계 |
| `part08/chapter-02` | 백엔드 API 구현 |
| `part08/chapter-03` | RAG 파이프라인 구축 |
| `part08/chapter-04` | 프론트엔드 개발 |
| `part08/chapter-05` | 통합 및 테스트 |

### PART 09. 클라우드 배포

| 브랜치 | 내용 |
|--------|------|
| `part09/chapter-01` | Docker 컨테이너화 |
| `part09/chapter-02` | 클라우드 배포 옵션 |
| `part09/chapter-04` | 모니터링과 로깅 |

### PART 10. 3권 준비

| 브랜치 | 내용 |
|--------|------|
| `part10/chapter-01` | 2권 내용 복습 |
| `part10/chapter-02` | 3권 미리보기 |

## 기술 스택

- **언어**: Python 3.11~3.14 (3.12로 검증)
- **LLM 프레임워크**: LangChain 1.5.2 (`langchain-core` 1.8.5, 옛 API는 `langchain-classic` 1.1.0)
- **로컬 LLM**: Ollama (`llama3.2`)
- **임베딩 모델**: Ollama `nomic-embed-text`·`mxbai-embed-large`, sentence-transformers 6.3.0
- **벡터 데이터베이스**: Chroma (`langchain-chroma` 1.2.0), FAISS (`faiss-cpu` 1.16.0), Qdrant·Weaviate·Pinecone(파트너 패키지)
- **웹 UI**: Streamlit 1.67.0
- **API 서버**: FastAPI 0.165.0 + Uvicorn 0.54.0
- **문서 처리**: pypdf, pdfplumber, PyMuPDF, python-docx

## 실행 준비

```bash
# Ollama 설치 후 모델 다운로드 (PART 00 Ch 03)
ollama pull llama3.2
ollama pull nomic-embed-text
ollama pull mxbai-embed-large

# 환경 변수 (필요한 경우)
cp .env.example .env
```

## 라이선스

이 저장소는 [깊이 파는 LangChain과 생성형 AI 2권](https://text.ibetter.kr/langchain-vol2) 교재의 실습 코드입니다.
