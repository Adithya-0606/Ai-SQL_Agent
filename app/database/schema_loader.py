from sqlalchemy import inspect

from app.database.connection import engine


def load_schema():

    inspector = inspect(engine)

    schema_text = ""


    # get all tables

    tables = inspector.get_table_names()


    for table in tables:

        schema_text += f"\n{table}(\n"


        # get columns for each table

        columns = inspector.get_columns(table)


        for column in columns:

            column_name = column["name"]

            column_type = column["type"]

            schema_text += (
                f"   {column_name} {column_type},\n"
            )


        schema_text += ")\n"


    return schema_text