from typing import Dict
from src.schemas.plan import Plan
from src.tools.registry import TOOLS


def execute_plan(plan: Plan) -> float:
    """
    Executes a verified plan using registered tools only.
    """

    results: Dict[str, float] = {}

    for step in plan.steps:
        a = step.a
        b = step.b

        # Resolve operands
        a_val = results[a] if isinstance(a, str) else float(a)
        b_val = results[b] if isinstance(b, str) else float(b)

        # Fetch tool
        tool_fn = TOOLS.get(step.tool)
        if not tool_fn:
            raise ValueError(f"Tool '{step.tool}' not registered")

        # Execute tool
        result = tool_fn(a_val, b_val)

        results[step.id] = result

    return results[plan.final]
