## Code Details

Your chatbot remembers context because each request sends the entire conversation history to the model.

The LLM itself **does not store memory** — your application stores it and sends it back with every request.


**Limitations**
1. ConversationBufferMemory stores entire history. so memory grows
2. token limit breaks because memory grows
3. Not scalable, memory is stored in memory/ non-persistent. 
3. slow response higher cost
4. Use ConversationSummaryMemory, ConversationBufferWindowMemory, redis, vector db.

---
## Message Interaction Flow

```mermaid
sequenceDiagram
participant User
participant Chatbot
participant Memory
participant LLM

User->>Chatbot: Send message
Chatbot->>Memory: add_user_message()
Chatbot->>Memory: get history
Memory-->>Chatbot: conversation history
Chatbot->>LLM: send full message list
LLM-->>Chatbot: generate response
Chatbot->>Memory: add_ai_message()
Chatbot-->>User: return response
```

---
