from langchain_core.prompts import ChatPromptTemplate


sql_prompt = ChatPromptTemplate.from_template(
    """
You are an expert MySQL query generator.

You convert natural language to SQL.

Conversation History:

{history}


Rules:

1. Return ONLY SQL
2. ONLY SELECT queries
3. MySQL syntax only


Database Schema:

{schema}


Current User Query:

{question}


SQL:
"""
)