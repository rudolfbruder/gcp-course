# GCP course (Vista, ING's Google Cloud)

Written 2026-12-13. A video course about the Vista platform (ING's Google Cloud), using
KCT (Key Control Testing) as the source of demo code.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # fill in your project, region, bucket
```
In Workbench, login is automatic (episode 3). On a laptop: `gcloud auth application-default login`.

## The example: a help desk for employees

From episode 4 on, the examples build one thing: a help desk agent that answers employee
questions (printer, laptop, leave, desks, badges). Articles live in the bucket; contacts and
tickets live in BigQuery. The fake data and its seeder: [`data/helpdesk/`](data/helpdesk/).

## Running the examples

- Each episode has a notebook (`.ipynb`): open it in JupyterLab and run the cells from the top.
  Inputs you may change are variables in capitals (for example `NAME = ...`).
- ADK agents stay in `.py` files in their own folder (`hello_agent/agent.py`), because `adk run`
  and `adk web` need them there; the notebook next to the folder talks to the agent.
- `.env` is found from the notebook's folder upwards, so keep the notebooks inside the repository.
- Before committing: **Edit > Clear All Outputs**, then save. Outputs can contain data.
  `python -m unittest` fails when a committed notebook has outputs.

## Episodes

One folder per episode in `episodes/`: notes in `README.md`, notebooks next to it (numbered in reading order), agents in their own folder.

1. [Vista and Workbench](episodes/01-vista-and-workbench/): What Vista is, what a Workbench machine is, and how JupyterLab sits on top of it.
2. [First notebook and packages](episodes/02-first-notebook-and-packages/): Run Python in a notebook, then install the packages for the course.
3. [Login, project, settings and secrets](episodes/03-login-settings-secrets/): Who the code runs as, in which project and region, and where settings and secrets live.
4. [Data: Cloud Storage and BigQuery](episodes/04-data-storage-and-bigquery/): Files in a bucket, then a small project tracker in BigQuery.
5. [Gemini from Python](episodes/05-gemini-from-python/): First a clean call to the Gemini web API, with nothing but `requests`. Then the same with Google's package `google-genai`, to show what the package does for us.
6. [Structured JSON output](episodes/06-structured-output/): Answers that code can read: always the same fields, with the right types.
7. [Embeddings and vector search](episodes/07-embeddings-and-vector-search/): Search by meaning instead of by words: "my screen is black" finds "My laptop is broken".
8. [First ADK agent, with tools and instructions in files](episodes/08-first-adk-agent/): The smallest agent, then tools, then the instruction moved into a file.
9. [Debugging and testing agents](episodes/09-debugging-and-testing-agents/): See what the agent does (`adk web`), and test it without the cloud.
10. [Agents with real data, memory, and several agents](episodes/10-real-data-memory-multi-agent/): Tools that read our data, what an agent remembers, and agents working in a row.
11. [Coding with AI: Copilot, skills, MCP, spec first](episodes/11-coding-with-ai/): Let an AI assistant write code with you, with the right instructions, skills and documentation.

Not in the course for now: **deployment** (Cloud Run, Agent Engine). We do not know the ING process for it yet.

### Extras (later)

- Evaluation with `adk eval` and golden test sets.
- Grounded answers with citations that code checks (as KCT verifies its quotes).

## Things to keep in mind

- Vista cannot be reached from the local PC. Copilot on the laptop works on fake data and
  tests; real runs happen in Vista. Code moves through git (Azure Repos today).
- Vista has JupyterLab; Vertex AI Workbench should also be there.
- Still unknown: whether Copilot or Gemini assistants are allowed inside Vista, and which
  internet addresses the laptop and Vista can reach.

## Sources checked for agentic coding

### Skills

- [google/skills](https://github.com/google/skills): Google's official Agent Skills for
  Google Cloud (launched April 2026, still growing).
- [Announcement on the Google Cloud blog](https://cloud.google.com/blog/topics/developers-practitioners/level-up-your-agents-announcing-googles-official-skills-repository)
- [Google Cloud docs: cross-product agent skills](https://docs.cloud.google.com/docs/devtools/cross-product-agent-skills)
- [Tutorial: Google Cloud skills, complete guide](https://dev.to/googleai/google-cloud-skills-tutorial-the-complete-guide-to-ai-powered-cloud-operations-13d9)
- [GitHub docs: about agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills):
  Copilot reads project skills from `.github/skills`, `.claude/skills`, `.agents/skills`.

### ADK for coding assistants

- [ADK: Coding with AI](https://adk.dev/tutorials/coding-with-ai/): llms.txt, the mcpdoc
  MCP server, Agents CLI with coding skills.
- [adk.dev/llms.txt](https://adk.dev/llms.txt): the ADK docs for AI tools.
- [awesome-adk-agents](https://github.com/Sri-Krishna-V/awesome-adk-agents): community
  examples of ADK agents.

### MCP servers for Google Cloud

- [google/mcp](https://github.com/google/mcp): list of Google's MCP servers (BigQuery,
  Cloud Run, gcloud, Cloud SQL, GKE, Cloud Storage, ...).
- [Supported products and endpoints](https://docs.cloud.google.com/mcp/supported-products)
- [Blog: 50+ managed MCP servers](https://cloud.google.com/blog/products/ai-machine-learning/google-managed-mcp-servers-are-available-for-everyone)
- [BigQuery MCP server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp):
  hosted by Google, OAuth and IAM, no API keys. Some servers are still Preview.

### GitHub Copilot customization

- [awesome-copilot](https://awesome-copilot.github.com/): community agents, instructions,
  prompts and skills.
  ([agents](https://github.github.com/awesome-copilot/agents),
  [instructions](https://github.github.com/awesome-copilot/instructions))
- [GitHub customization library](https://docs.github.com/en/copilot/tutorials/customization-library)

### Vertex AI Workbench (managed JupyterLab in Google Cloud)

Workbench is Google's managed JupyterLab: the same JupyterLab used in ING, but run as a
Google Cloud instance, with BigQuery, Cloud Storage and Gemini built in.

- [Product page](https://cloud.google.com/vertex-ai-workbench) (Google is renaming it to
  "Agent Platform Workbench")
- [Introduction to Workbench](https://cloud.google.com/vertex-ai/docs/workbench/introduction)
- [Choose a notebook solution](https://docs.cloud.google.com/vertex-ai/docs/workbench/notebook-solution):
  Workbench versus Colab Enterprise
- [Workbench in the Cloud console](https://console.cloud.google.com/vertex-ai/workbench/instances):
  where instances live (open it inside the Vista project)
- [Notebooks overview](https://cloud.google.com/notebooks)

Screenshots of Workbench are in two Google codelabs (older "Managed Notebooks" console, but JupyterLab looks the same):
- [Codelab: Workbench intro, BigQuery and TensorFlow](https://codelabs.developers.google.com/vertex-workbench-intro)
- [Codelab: notebook executor](https://codelabs.developers.google.com/vertex_notebook_executor)

### AI coding inside Vista (JupyterLab / Workbench)

- [Gemini CLI in Workbench](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/gemini-cli):
  a tile in the JupyterLab launcher; admins can block it by policy.
- [Workbench notebook features](https://docs.cloud.google.com/vertex-ai/docs/workbench/notebook-solution):
  Gemini code completion and "Help me code".
- [Notebook Intelligence](https://pypi.org/project/notebook-intelligence/): community
  JupyterLab extension with Copilot agent mode; needs a Copilot subscription.
  ([blog](https://blog.jupyter.org/building-ai-agents-for-jupyterlab-using-notebook-intelligence-0515d4c41a61))
