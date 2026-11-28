from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama

# 도구 정의
@tool
def search(query: str) -> str:
    """웹에서 정보를 검색합니다."""
    # 실제로는 검색 API를 호출한다. 여기서는 정해 둔 예시 문장을 돌려준다
    return "(예시 데이터) 서울 인구는 9,300,000명입니다."

@tool
def calculator(expression: str) -> str:
    """수식을 계산합니다. 예: 9300000 / 2"""
    # 예제용이다. 실제 서비스에서는 eval을 쓰지 않는다
    return str(eval(expression, {"__builtins__": {}}, {}))

# 에이전트 생성
llm = ChatOllama(model="llama3.2", temperature=0)
agent = create_agent(llm, tools=[search, calculator])

# 실행
result = agent.invoke({"messages": [("user", "서울 인구는 몇 명이고, 그 절반은?")]})
print(result["messages"][-1].content)
