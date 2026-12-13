# GCP course (Vista, ING's Google Cloud)

Written 2026-12-13. A video course about the Vista platform (ING's Google Cloud), using
KCT (Key Control Testing) as the source of demo code.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # fill in your project, region, bucket
```
In Workbench, login is automatic (episode 05). On a laptop: `gcloud auth application-default login`.

## Running the examples

- **In the terminal**: `python episodes/08-bigquery/03_list_projects.py`.
- **In Jupyter**: paste the whole `.py` file into one cell and run it. The scripts have their
  inputs as variables at the top (for example `NAME = ...`), so change them there.
  One exception: `episodes/04-first-adk-agent/02_run_agent.py`: in a notebook, replace the last
  line with `await ask("Hello!")`, because Jupyter already runs an async loop.
- `.env` is found from the folder you are in, upwards, so start inside the repository.
- Notebooks (`.ipynb`) open directly in JupyterLab.

## Episodes

One folder per episode in `episodes/`: notes in `README.md`, example scripts next to it, numbered in reading order (`01_`, `02_`, ...). Agent folders keep plain names, because ADK and Python imports need them; each README says where they fit. Each README also says which earlier episodes it needs.

### Done or planned

- [1. Introduction to Vista](episodes/01-introduction/)
- [2. Hello world in Python in Jupyter](episodes/02-hello-world/)
- [3. How to get packages](episodes/03-packages/)
- [4. First agent in ADK](episodes/04-first-adk-agent/)

### Basics

- [5. Auth and project setup](episodes/05-auth-and-project/)
- [6. Secrets and configuration](episodes/06-secrets-and-config/)
- [7. Cloud Storage from Python](episodes/07-cloud-storage/)
- [8. BigQuery from Python](episodes/08-bigquery/)
- [9. A plain Gemini call without ADK](episodes/09-plain-gemini-call/)

### ADK series

- [10. Agent with tools](episodes/10-agent-with-tools/)
- [11. Instructions in files](episodes/11-instructions-in-files/)
- [12. Debugging with adk web](episodes/12-adk-web/)
- [13. Agent with real data](episodes/13-agent-with-real-data/)
- [14. Testing agents without the cloud](episodes/14-testing-agents/)
- [15. Multi-agent](episodes/15-multi-agent/)
- [16. Sessions, state and memory](episodes/16-sessions-and-memory/)

### Agentic coding

- [17. Copilot agent mode basics](episodes/17-copilot-agent-mode/)
- [18. Skills](episodes/18-skills/)
- [19. MCP](episodes/19-mcp/)
- [20. Spec first, then code](episodes/20-spec-first/)
- [21. Guardrails in a bank](episodes/21-guardrails/)

### To production

- [22. From notebook to app](episodes/22-notebook-to-app/)
- [23. Deploy](episodes/23-deploy/)
- [24. Cost, quotas and logging](episodes/24-cost-and-logging/)
- [25. Data security in a bank](episodes/25-data-security/)

### Capstone

- [26. Capstone: mini-KCT end to end](episodes/26-capstone-mini-kct/)

### Extras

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
