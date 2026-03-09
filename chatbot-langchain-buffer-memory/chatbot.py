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
