from langchain_core.output_parsers import StrOutputParser

from app.llm.prompts import sql_prompt
from app.llm.groq_client import llm

from app.database.schema_loader import load_schema
from app.memory.chat_memory import (
    get_session_history
)


parser = StrOutputParser()


def generate_sql(
    question: str,
    session_id: str
):

    schema = load_schema()

    history = get_session_history(
        session_id
    )


    # convert messages to text

    history_text = ""

    for msg in history.messages:

        history_text += (
            f"{msg.type}: {msg.content}\n"
        )


    chain = sql_prompt | llm | parser


    result = chain.invoke(
        {
            "question": question,
            "schema": schema,
            "history": history_text
        }
    )


    # store conversation

    history.add_user_message(
        question
    )

    history.add_ai_message(
        result
    )


    return result