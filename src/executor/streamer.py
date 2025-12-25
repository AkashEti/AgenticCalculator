import json
from typing import Dict
from src.schemas.plan import Plan
from src.tools.registry import TOOLS


def sse_event(event: str, data: Dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


def sse_event_generator(plan: Plan):
    """
    Streams execution steps using registered tools.
    """

    results: Dict[str, float] = {}

    for step in plan.steps:
        a = step.a
        b = step.b

        a_val = results[a] if isinstance(a, str) else float(a)
        b_val = results[b] if isinstance(b, str) else float(b)

        tool_fn = TOOLS.get(step.tool)
        if not tool_fn:
            raise ValueError(f"Tool '{step.tool}' not registered")

        result = tool_fn(a_val, b_val)
        results[step.id] = result

        yield sse_event(
            "step",
            {
                "id": step.id,
                "tool": step.tool,
                "inputs": [a, b],
                "resolved_inputs": [a_val, b_val],
                "result": result,
            },
        )

    yield sse_event(
        "done",
        {
            "final_step": plan.final,
            "result": results[plan.final],
        },
    )
