from pydantic import BaseModel, Field, field_validator
from typing import List, Union


class Step(BaseModel):
    id: str
    tool: str
    a: Union[float, str]
    b: Union[float, str]

    @field_validator("tool")
    @classmethod
    def validate_tool(cls, v):
        allowed = {"add", "subtract", "multiply", "divide"}
        if v not in allowed:
            raise ValueError(f"Invalid tool: {v}")
        return v


class Plan(BaseModel):
    steps: List[Step]
    final: str

    @field_validator("final")
    @classmethod
    def final_must_exist(cls, v, info):
        steps = info.data.get("steps", [])
        step_ids = {step.id for step in steps}
        if v not in step_ids:
            raise ValueError(f"Final step '{v}' not found in steps")
        return v
