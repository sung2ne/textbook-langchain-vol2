def batch_qa(rag, questions, batch_size=5):
    """질문을 batch_size개씩 묶어 처리"""
    results = []
    for i in range(0, len(questions), batch_size):
        batch = questions[i:i + batch_size]
        # batch()는 묶음 안의 질문을 스레드로 나눠 동시에 보낸다
        outputs = rag.qa_chain.batch(batch)
        results.extend(output["result"] for output in outputs)
    return results
