# 10. Agents with real data, memory, and several agents

Tools that read our data, what an agent remembers, and agents working in a row.

## Agent with real data

### What to show
- Tools that read Cloud Storage or BigQuery (KCT's parsing agent).

## Sessions, state and memory

### What to show
- What the agent remembers between turns.

## Multi-agent

### What to show
- Sequential, parallel and loop agents; passing results between them.

## Examples

Read in this order:

1. [`pipeline_agent/agent.py`](pipeline_agent/agent.py): writer, then reviewer.
2. [`01_pipeline_agent.ipynb`](01_pipeline_agent.ipynb): run it and see both answers in the session state.
