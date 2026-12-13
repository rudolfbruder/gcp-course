# 4. First agent in ADK

## Goal
A minimal ADK agent that answers in a notebook.

## What to show
- Install `google-adk`, an agent folder with `agent.py` and `.env`.
- Run it from a notebook, then with `adk run`.
- Uses Gemini through Vertex AI with the machine's identity: no API key.

## Check before recording
- Can `adk web` open a port in Workbench?

## Examples

- [`hello_agent/.env.example`](hello_agent/.env.example)
- [`hello_agent/__init__.py`](hello_agent/__init__.py)
- [`hello_agent/agent.py`](hello_agent/agent.py)
- [`run_agent.py`](run_agent.py)
