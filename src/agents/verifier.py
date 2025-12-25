from typing import Set
from src.schemas.plan import Plan


ALLOWED_TOOLS = {"add", "subtract", "multiply", "divide"}


def verify_plan(plan: Plan) -> None:
    """
    Verifies that a plan is safe and valid before execution.

    Rules enforced:
    - Only allowed tools are used
    - Each step references only numbers or previous step IDs
    - Step IDs are unique
    - No forward references
    - Final step exists
    """

    seen_step_ids: Set[str] = set()

    for step in plan.steps:
        # -----------------------------
        # Step ID uniqueness
        # -----------------------------
        if step.id in seen_step_ids:
            raise ValueError(f"Duplicate step id detected: {step.id}")
        seen_step_ids.add(step.id)

        # -----------------------------
        # Allowed tool check
        # -----------------------------
        if step.tool not in ALLOWED_TOOLS:
            raise ValueError(f"Tool '{step.tool}' is not allowed")

        # -----------------------------
        # Operand reference checks
        # -----------------------------
        for operand in (step.a, step.b):
            if isinstance(operand, str):
                if operand not in seen_step_ids:
                    raise ValueError(
                        f"Invalid reference '{operand}' in step '{step.id}'. "
                        "References must point to previous steps."
                    )

    # -----------------------------
    # Final step validation
    # -----------------------------
    if plan.final not in seen_step_ids:
        raise ValueError(f"Final step '{plan.final}' does not exist in plan")

    # If no exception raised, plan is valid
