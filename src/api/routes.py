from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import AsyncGenerator

from src.agents.planner import generate_plan
from src.agents.verifier import verify_plan
from src.executor.engine import execute_plan
from src.executor.streamer import sse_event_generator
from src.schemas.plan import Plan

router = APIRouter(tags=["calculator"])


# -----------------------------
# Request / Response models
# -----------------------------

class PlanRequest(BaseModel):
    expression: str


class ExecuteRequest(BaseModel):
    plan: Plan


# -----------------------------
# Routes
# -----------------------------

@router.post("/plan", response_model=Plan)
async def create_plan(request: PlanRequest):
    """
    Generate an execution plan from a math expression.
    No calculation happens here.
    """

    try:
        plan = await generate_plan(request.expression)
        verify_plan(plan)
        return plan
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/execute")
async def execute(plan_request: ExecuteRequest):
    """
    Execute a previously generated plan.
    Returns final result + execution trace.
    """

    try:
        verify_plan(plan_request.plan)
        execution_result = execute_plan(plan_request.plan)
        return execution_result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/execute/stream")
async def execute_stream(plan_request: ExecuteRequest):
    """
    Execute plan step-by-step and stream execution events (SSE).
    """

    try:
        verify_plan(plan_request.plan)

        async def event_stream() -> AsyncGenerator[str, None]:
            async for event in sse_event_generator(plan_request.plan):
                yield event

        return StreamingResponse(
            event_stream(),
            media_type="text/event-stream",
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
