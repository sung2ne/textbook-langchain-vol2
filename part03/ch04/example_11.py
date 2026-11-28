from langchain_core.callbacks import StreamingStdOutCallbackHandler
from langchain_ollama import OllamaLLM
from langchain_classic.chains import RetrievalQA

# 스트리밍 LLM
streaming_llm = OllamaLLM(
    model="llama3.2",
    callbacks=[StreamingStdOutCallbackHandler()]
)

qa = RetrievalQA.from_chain_type(
    llm=streaming_llm,
    chain_type="stuff",
    retriever=retriever
)

# 스트리밍 실행
qa.invoke("RAG의 장점은?")
