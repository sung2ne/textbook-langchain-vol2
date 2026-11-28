from langchain_ollama import OllamaEmbeddings

# 임베딩 생성
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector = embeddings.embed_query("검색할 텍스트")
print(len(vector))  # 768


from langchain_chroma import Chroma
from langchain_core.documents import Document

docs = [
    Document(page_content="LangChain은 LLM 애플리케이션을 만드는 프레임워크입니다."),
    Document(page_content="RAG는 Retrieval-Augmented Generation의 약자입니다. 검색 결과를 활용하여 LLM의 답변을 개선합니다."),
    Document(page_content="벡터 데이터베이스는 임베딩 벡터를 저장하고 유사도 검색을 수행합니다."),
]

# 벡터 저장소 생성
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="./chroma_db"
)


from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

prompt = ChatPromptTemplate.from_template(
    "다음 문맥을 바탕으로 질문에 답하세요.\n\n문맥:\n{context}\n\n질문: {question}"
)

# RAG 체인 (LCEL)
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | OllamaLLM(model="llama3.2")
    | StrOutputParser()
)

answer = rag_chain.invoke("RAG가 뭐야?")
print(answer)


# 하이브리드 검색
from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

bm25_retriever = BM25Retriever.from_documents(docs)
vector_retriever = vectorstore.as_retriever()

hybrid = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.5, 0.5]  # BM25 50%, 벡터 50%
)
results = hybrid.invoke("벡터 데이터베이스")


from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    separators=["\n\n", "\n", ".", " ", ""]
)
chunks = splitter.split_documents(docs)
print(len(chunks))  # 3


# 평가 예시 (PART 06 Ch 01)
def precision_at_k(retrieved, relevant, k):
    retrieved_k = set(retrieved[:k])
    if not retrieved_k:
        return 0.0
    # 검색 결과가 k개보다 적으면 실제로 가져온 개수로 나눈다(k로 나누는 정의도 있다)
    return len(retrieved_k & set(relevant)) / len(retrieved_k)

retrieved = ["doc1", "doc3", "doc5", "doc2", "doc7"]
relevant = ["doc1", "doc2", "doc4"]
print(f"{precision_at_k(retrieved, relevant, 3):.2f}")  # 0.33


# FastAPI 스트리밍 (SSE)
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from langchain_ollama import OllamaLLM

app = FastAPI()
stream_llm = OllamaLLM(model="llama3.2")

async def generate(question: str):
    async for chunk in stream_llm.astream(question):
        yield f"data: {json.dumps({'type': 'token', 'data': chunk})}\n\n"
    yield f"data: {json.dumps({'type': 'done'})}\n\n"

@app.get("/stream")
async def stream(question: str):
    return StreamingResponse(
        generate(question),
        media_type="text/event-stream"
    )
