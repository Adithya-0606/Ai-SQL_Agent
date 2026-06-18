from langchain_core.output_parsers import StrOutputParser

from app.llm.groq_client import llm
from app.llm.fix_prompts import fix_sql_prompt

from app.database.schema_loader import load_schema


parser = StrOutputParser()


def fix_sql(bad_query: str, error: str):

    schema = load_schema()

    chain = fix_sql_prompt | llm | parser

    result = chain.invoke(
        {
            "schema": schema,
            "bad_query": bad_query,
            "error": error
        }
    )

    return result