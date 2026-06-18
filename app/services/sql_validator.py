# Dangerous SQL keywords

FORBIDDEN_KEYWORDS = [
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "UPDATE",
    "INSERT"
]


def validate_sql(query: str):

    # normalize to uppercase

    query_upper = query.upper()


    # check forbidden words

    for keyword in FORBIDDEN_KEYWORDS:

        if keyword in query_upper:
            raise ValueError(
                f"Dangerous query detected: {keyword}"
            )


    # only SELECT allowed

    if not query_upper.strip().startswith("SELECT"):
        raise ValueError(
            "Only SELECT queries allowed"
        )


    return True