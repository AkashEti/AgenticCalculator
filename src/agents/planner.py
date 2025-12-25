import json
import os
from pathlib import Path
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from src.schemas.plan import Plan

llm = ChatOllama(
    model="qwen2.5:7b-instruct",
    temperature=0,
    top_p=1
)

# Get the absolute path to the prompts directory
_prompts_dir = Path(__file__).parent.parent / "prompts"
file_path = _prompts_dir / "planner.txt"
with open(file_path, 'r', encoding='utf-8') as file:
    system_prompt = file.read()

async def generate_plan(expression):
    """Generate a plan for the given mathematical expression"""
    response = llm.invoke([('system', system_prompt), ('user', expression)])
    try:
        plan_dict = json.loads(response.content)
        print(response.content)
        plan = Plan(**plan_dict)
        return plan
    except json.JSONDecodeError:
        raise ValueError("Planner output is not valid JSON")