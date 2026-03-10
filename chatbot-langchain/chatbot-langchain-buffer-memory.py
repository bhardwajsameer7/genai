from langchain_classic.memory import ConversationBufferMemory
from dotenv import load_dotenv
from llm.llm import get_llm

#Load environment values
load_dotenv()

#Create LLM object
llm = get_llm()

#memory is created here.
memory = ConversationBufferMemory(return_messages=True)

print("AI Chatbot with Memory (type exit to quit)")


while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    # store user message
    memory.chat_memory.add_user_message(user_input)

    #print("Stored in Memory:::",memory)

    # This returns message list holding previous messages
    history = memory.chat_memory.messages

    # call LLM directly using LangChain message objects
    response = llm.invoke(history)

    ai_text = response.content

    # store AI message
    memory.chat_memory.add_ai_message(ai_text)
    
    #print("AI response stored in Memory:::",memory)

    print("\nAI:", response)
