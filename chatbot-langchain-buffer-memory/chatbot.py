from langchain_classic.memory import ConversationBufferMemory
from openrouter_llm import call_llm

#memory is created here.
memory = ConversationBufferMemory(return_messages=True)

print("AI Chatbot with Memory (type exit to quit)")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    # memory.chat_memory is the object that holds list of messages
    #add_user_message is method to add message in list.
    memory.chat_memory.add_user_message(user_input)

    # This returns message list holdimng previous messages
    history = memory.chat_memory.messages

    messages = []

    # LangChain has HumanMessage , AIMessage like structure.
    # Restructuring because LLM model uses this structure.
    for msg in history:
        if msg.type == "human":
            messages.append({"role": "user", "content": msg.content})
        else:
            messages.append({"role": "assistant", "content": msg.content})

    #Call LLM model.
    response = call_llm(messages)
    
    #Store response in memory
    memory.chat_memory.add_ai_message(response)

    print("\nAI:", response)



### CODE DETAILS ####

"""Your chatbot remembers context because each 
request sends the entire conversation history to the model.
The LLM itself does not store memory — your code does."""


### Work Flow ###
"""User Input
   ↓
Store in memory
(add_user_message)
   ↓
Get conversation history
(memory.chat_memory.messages)
   ↓
Convert to OpenRouter format
   ↓
Send to LLM
   ↓
Receive response
   ↓
Store AI response
(add_ai_message)
   ↓
Repeat """

#### Limitations ### 
"""
1. ConversationBufferMemory stores entire history. so memory grows
2. token limit breaks because memory grows
3. Not scalable, memory is stored in memory/ non-persistent. 
3. slow response higher cost
4. Use ConversationSummaryMemory, ConversationBufferWindowMemory, redis, vector db.
"""