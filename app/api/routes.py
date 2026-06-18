from fastapi import APIRouter

from app.models.request_models import QueryRequest
from app.models.response_models import QueryResponse

from app.agents.sql_agent import run_sql_agent


router = APIRouter()


@router.post(
    "/query",
    response_model=QueryResponse
)
def query_database(
    request: QueryRequest
):

    result = run_sql_agent(
        request.question,
        request.session_id
    )

    return result