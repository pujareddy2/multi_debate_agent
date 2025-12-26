Multi Agent Debate
===================

Minimal project that runs a deterministic multi-agent debate using a LangGraph DAG.

Quick start
-----------

- Install requirements (virtualenv recommended):

```powershell
python -m pip install -r multi_agent_debate/requirements.txt
```

- Run debate:

```powershell
python multi_agent_debate/run_debate.py
```

- Generate DAG diagram (PNG/SVG) from Python:

```py
from multi_agent_debate.run_debate import generate_dag_diagram
generate_dag_diagram(output_dir="multi_agent_debate/logs")
```

Tests
-----

Run unit tests with the standard library:

```powershell
python -m unittest discover multi_agent_debate/tests -v
```

Notes
-----
- This project currently does not call any LLMs or LangGraph nodes that invoke external models. The `langgraph` package is used to demonstrate the DAG structure and is required.
- Logs are written to `multi_agent_debate/logs/`.

