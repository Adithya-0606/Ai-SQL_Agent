from langchain_core.prompts import ChatPromptTemplate


fix_sql_prompt = ChatPromptTemplate.from_template(
    """
You are an expert MySQL query fixer.

The SQL query below failed.

Database Schema:

{schema}


Failed Query:

{bad_query}


Database Error:

{error}


Task:

Fix the SQL query.

Rules:

1. Return ONLY corrected SQL
2. No explanation
3. ONLY SELECT queries


Corrected SQL:
"""
)