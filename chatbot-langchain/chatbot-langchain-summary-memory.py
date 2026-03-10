from langchain_classic.memory  import ConversationSummaryMemory
from dotenv import load_dotenv
from llm.llm import get_llm
from langchain_classic.schema import HumanMessage

# Load environment variables
load_dotenv()

# Create LLM object
llm = get_llm()

# Create summary memory
memory = ConversationSummaryMemory(
    llm=llm,
    return_messages=True
)

print("AI Chatbot with Summary Memory (type exit to quit)")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    # Load previous memory variables
    memory_variables = memory.load_memory_variables({})

    history = memory_variables["history"]

    # Add new user message
    history.append(HumanMessage(content=user_input))

    # Call LLM
    response = llm.invoke(history)

    ai_text = response.content

    # Save conversation turn to memory
    memory.save_context(
        {"input": user_input},
        {"output": ai_text}
    )

    #latest summary 
    print("\nCurrent Summary:", memory.buffer)

    print("\nAI:", ai_text)