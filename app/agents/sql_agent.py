from app.llm.chains import generate_sql
from app.llm.fix_chain import fix_sql

from app.services.sql_validator import validate_sql
from app.database.executor import execute_query


def run_sql_agent(
    question: str,
    session_id: str
):

    try:

        # generate SQL with memory

        sql = generate_sql(
            question,
            session_id
        )

        print("\nGenerated SQL:")
        print(sql)


        validate_sql(sql)


        result = execute_query(sql)

        return {
            "sql": sql,
            "result": result
        }


    except Exception as first_error:

        print("\nExecution failed")

        print(first_error)

        print("\nTrying to fix SQL...")


        try:

            fixed_sql = fix_sql(
                sql,
                str(first_error)
            )

            print("\nFixed SQL:")
            print(fixed_sql)


            validate_sql(
                fixed_sql
            )


            result = execute_query(
                fixed_sql
            )

            return {
                "sql": sql,
                "result": result
            }


        except Exception as second_error:

            return (
                f"Agent failed: "
                f"{second_error}"
            )