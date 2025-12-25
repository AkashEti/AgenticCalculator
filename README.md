# 🧮 AgenticCalculator

**AgenticCalculator** is a backend-only, agent-based calculator that evaluates mathematical expressions **strictly using tools**, not direct computation.

The system demonstrates **deterministic, explainable agent behavior** by:

* Planning calculations step-by-step
* Executing each step using restricted math tools
* Streaming the plan and execution for UI visibility

This project is designed to illustrate **safe agentic architecture**, not raw arithmetic performance.

---

## ✨ Key Features

* 🔍 **Planner Agent**
  Breaks expressions into a step-by-step execution plan
  (no calculations performed by the model)

* 🧠 **Tool-Constrained Execution**
  Only the following tools are allowed:

  * `add(a, b)`
  * `subtract(a, b)`
  * `multiply(a, b)`
  * `divide(a, b)`

* 📜 **Explainable Reasoning**
  Users can see:

  * The generated plan
  * The order of execution
  * Each tool invocation

* 🛡 **Safe by Design**

  * No free-form arithmetic by the LLM
  * Deterministic execution engine
  * Explicit validation and error handling

* 🏗 **Extensible Architecture**

  * Clear separation of planning, validation, execution, and tools
  * Easily adaptable to other domains (finance, workflows, business logic)

---

## 🧠 Architecture Overview

```
User Expression
      ↓
Planner Agent (LLM)
      ↓
Structured Plan (JSON)
      ↓
Plan Validator
      ↓
Execution Engine
      ↓
Math Tools (add / subtract / multiply / divide)
      ↓
Final Result
```

The LLM **never computes results** — it only plans.

## 🚀 How It Works

1. **User submits an expression**

   ```
   2*3+5+(8-9)+4/3
   ```

2. **Planner Agent**

   * Converts expression into a JSON execution plan
   * Each step uses exactly two operands
   * No arithmetic is performed

3. **Plan Validation**

   * Checks structure, ordering, and tool usage

4. **Execution Engine**

   * Executes steps sequentially
   * Calls math tools only
   * Produces final result

---

## 🧪 Example Plan Output

```json
{
  "steps": [
    { "id": "s1", "tool": "multiply", "a": 2, "b": 3 },
    { "id": "s2", "tool": "subtract", "a": 8, "b": 9 },
    { "id": "s3", "tool": "divide", "a": 4, "b": 3 },
    { "id": "s4", "tool": "add", "a": "s1", "b": 5 },
    { "id": "s5", "tool": "add", "a": "s4", "b": "s2" },
    { "id": "s6", "tool": "add", "a": "s5", "b": "s3" }
  ],
  "final": "s6"
}
```

---

## 🤖 Model & Framework

* **LLM Runtime**: Ollama
* **Recommended Model**: `qwen2.5:7b-instruct`
* **Framework**: LangChain
* **API Framework**: FastAPI

This project runs **fully locally**.

---

## 🛠 Running the Project

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Start Ollama

```bash
ollama serve
ollama pull qwen2.5:7b-instruct
```

### 3️⃣ Run the API

```bash
python -m src.main
```

or

```bash
uvicorn src.main:app --reload
```

---

## 🎯 Why This Project Matters

AgenticCalculator is intentionally **over-engineered** for a calculator to demonstrate:

* Why agents should **plan, not act**
* Why tools should be **restricted**
* Why explainability beats raw intelligence
* Why deterministic systems scale better than “autonomous agents”

This pattern applies to:

* Financial calculations
* Business workflows
* Approval systems
* Compliance pipelines

---

## 📌 Non-Goals

* ❌ High-performance math
* ❌ Symbolic algebra
* ❌ Autonomous decision-making
* ❌ Hidden reasoning

---

## 📜 License

MIT License
