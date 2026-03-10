from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

#Create LLM object

def get_llm():
    
    llm = ChatOpenAI(model="nvidia/nemotron-3-nano-30b-a3b:free",
                 api_key=os.getenv("OPENROUTER_API_KEY"),
                 base_url="https://openrouter.ai/api/v1")
    
    return llm;


