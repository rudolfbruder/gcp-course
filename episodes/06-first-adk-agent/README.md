# 6. First ADK agent, with tools and instructions in files

The smallest agent, then tools, then the instruction moved into a file.

## First agent in ADK

### Goal
A minimal ADK agent that answers in a notebook.

### What to show
- Install `google-adk`, an agent folder with `agent.py` and `.env`.
- Run it from a notebook, then with `adk run`.
- Uses Gemini through Vertex AI with the machine's identity: no API key.

### Check before recording
- Can `adk web` open a port in Workbench?

## Agent with tools

### What to show
- Python functions as tools; docstrings as descriptions.
- How the model chooses a tool.

## Instructions in files

### What to show
- Prompts in `prompts/*.md`, versioned and reviewed like code (KCT pattern).

## Examples

Read in this order:

1. [`hello_agent/agent.py`](hello_agent/agent.py): the smallest agent. ADK needs it in a file (`adk run hello_agent`, `adk web`).
2. [`01_first_agent.ipynb`](01_first_agent.ipynb): talk to it from a notebook.
3. [`tools_agent/agent.py`](tools_agent/agent.py): tools are plain functions.
4. [`02_tools_agent.ipynb`](02_tools_agent.ipynb): call a tool yourself, then let the agent call it.
5. [`prompts/prompt_agent.md`](prompts/prompt_agent.md) and [`prompt_agent/agent.py`](prompt_agent/agent.py): the instruction in a file.
6. [`03_prompt_agent.ipynb`](03_prompt_agent.ipynb): show the prompt and talk to the agent.
