# 역할별 에이전트 (위 블록의 llm·search를 이어서 사용)
researcher = create_agent(
    llm,
    tools=[search],
    system_prompt="당신은 연구원입니다. 도구로 정보를 수집하세요.",
    name="researcher",
)

writer = create_agent(
    llm,
    tools=[],
    system_prompt="당신은 작성자입니다. 수집된 정보로 보고서를 작성하세요.",
    name="writer",
)

reviewer = create_agent(
    llm,
    tools=[],
    system_prompt="당신은 검토자입니다. 보고서의 품질을 검토하세요.",
    name="reviewer",
)

# 팀 구성
team = [researcher, writer, reviewer]
