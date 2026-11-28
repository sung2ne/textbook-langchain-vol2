from typing import TypedDict
from langgraph.graph import StateGraph, END

# 상태 정의
class AgentState(TypedDict):
    messages: list
    next_step: str

# 노드 정의 (상태를 받아 바꿀 값을 돌려준다)
def research_node(state: AgentState) -> dict:
    return {"messages": state["messages"] + ["자료 조사"], "next_step": "analyze"}

def analyze_node(state: AgentState) -> dict:
    return {"messages": state["messages"] + ["분석"], "next_step": "write"}

def write_node(state: AgentState) -> dict:
    return {"messages": state["messages"] + ["보고서 작성"], "next_step": "end"}

# 그래프 생성
graph = StateGraph(AgentState)

# 노드 추가
graph.add_node("research", research_node)
graph.add_node("analyze", analyze_node)
graph.add_node("write", write_node)

# 엣지 추가
graph.set_entry_point("research")
graph.add_edge("research", "analyze")
graph.add_edge("analyze", "write")
graph.add_edge("write", END)

# 컴파일
chain = graph.compile()

# 실행
result = chain.invoke({"messages": [], "next_step": ""})
print(result["messages"])  # ['자료 조사', '분석', '보고서 작성']
