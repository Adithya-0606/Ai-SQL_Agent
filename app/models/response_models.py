from pydantic import BaseModel
from typing import Any


class QueryResponse(BaseModel):

    sql: str

    result: Any