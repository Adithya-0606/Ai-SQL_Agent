from sqlalchemy import text
from app.database.connection import engine


def execute_query(query: str):

    try:

        with engine.connect() as connection:

            result = connection.execute(
                text(query)
            )

            rows = result.fetchall()

            # convert Row objects to normal lists

            data = [
                list(row)
                for row in rows
            ]

            return data


    except Exception as e:

        raise Exception(
            f"Database execution error: {e}"
        )