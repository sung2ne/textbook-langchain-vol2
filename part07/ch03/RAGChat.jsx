import React, { useState } from 'react';

const API_URL = 'http://localhost:8000';

function RAGChat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim()) return;

    // 사용자 메시지 추가
    const userMessage = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/query`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: input, k: 5 })
      });

      const data = await response.json();

      // 어시스턴트 메시지 추가
      const assistantMessage = {
        role: 'assistant',
        content: data.answer,
        sources: data.sources
      };
      setMessages(prev => [...prev, assistantMessage]);

    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-container">
      <div className="messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <p>{msg.content}</p>
            {msg.sources && (
              <details>
                <summary>출처 ({msg.sources.length}개)</summary>
                <ul>
                  {msg.sources.map((src, i) => (
                    <li key={i}>{src.content.substring(0, 100)}...</li>
                  ))}
                </ul>
              </details>
            )}
          </div>
        ))}
      </div>

      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            // 한글 조합 중에 누른 Enter는 건너뛴다(조합 중이면 isComposing, 일부 브라우저는 keyCode 229)
            if (e.nativeEvent.isComposing || e.keyCode === 229) return;
            if (e.key === 'Enter') sendMessage();
          }}
          placeholder="질문을 입력하세요..."
          disabled={loading}
        />
        <button onClick={sendMessage} disabled={loading}>
          {loading ? '...' : '전송'}
        </button>
      </div>
    </div>
  );
}

export default RAGChat;
