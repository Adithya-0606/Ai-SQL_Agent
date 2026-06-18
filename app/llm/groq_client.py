from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY


# Create LLM connection

llm = ChatGroq(
    
    api_key=GROQ_API_KEY,

    model="openai/gpt-oss-20b",

    temperature=0
)