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

Needs episode 03 (packages). In Workbench the login is automatic (explained in episode 05); on a laptop run `gcloud auth application-default login` first.

Read in this order:

1. [`hello_agent/agent.py`](hello_agent/agent.py): The agent itself. Copy `hello_agent/.env.example` to `hello_agent/.env`, then `adk run hello_agent`.
2. [`02_run_agent.py`](02_run_agent.py): Runs the same agent from Python or a notebook. Imports `hello_agent`, so read that first.
