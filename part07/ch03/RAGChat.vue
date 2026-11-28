<template>
  <div class="chat-container">
    <div class="messages" ref="messagesRef">
      <div
        v-for="(msg, idx) in messages"
        :key="idx"
        :class="['message', msg.role]"
      >
        <p>{{ msg.content }}</p>

        <details v-if="msg.sources?.length">
          <summary>출처 ({{ msg.sources.length }}개)</summary>
          <ul>
            <li v-for="(src, i) in msg.sources" :key="i">
              {{ src.content.substring(0, 100) }}...
            </li>
          </ul>
        </details>
      </div>
    </div>

    <div class="input-area">
      <input
        v-model="input"
        @keydown.enter="onEnter"
        placeholder="질문을 입력하세요..."
        :disabled="loading"
      />
      <button @click="sendMessage" :disabled="loading">
        {{ loading ? '...' : '전송' }}
      </button>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      messages: [],
      input: '',
      loading: false,
      apiUrl: 'http://localhost:8000'
    };
  },

  methods: {
    onEnter(e) {
      // 한글 조합 중에 누른 Enter는 건너뛴다(조합 중이면 isComposing, 일부 브라우저는 keyCode 229)
      if (e.isComposing || e.keyCode === 229) return;
      this.sendMessage();
    },

    async sendMessage() {
      if (!this.input.trim()) return;

      // 사용자 메시지
      this.messages.push({
        role: 'user',
        content: this.input
      });

      const question = this.input;
      this.input = '';
      this.loading = true;

      try {
        const response = await fetch(`${this.apiUrl}/query`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ question, k: 5 })
        });

        const data = await response.json();

        // 어시스턴트 메시지
        this.messages.push({
          role: 'assistant',
          content: data.answer,
          sources: data.sources
        });

      } catch (error) {
        console.error('Error:', error);
        this.messages.push({
          role: 'assistant',
          content: '오류가 발생했습니다.'
        });
      } finally {
        this.loading = false;
      }
    }
  }
};
</script>
