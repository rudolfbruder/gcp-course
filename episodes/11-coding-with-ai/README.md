# 11. Coding with AI: Copilot, skills, MCP, spec first

Let an AI assistant write code with you, with the right instructions, skills and documentation.

## Copilot agent mode basics

### What to show
- `AGENTS.md`, `.github/copilot-instructions.md`, path-scoped
  `.github/instructions/*.instructions.md` with `applyTo:`.
- KCT's `AGENTS.md` and `.ai/guidelines/`.

### How files bind in Copilot (VS Code)

| What | Where | Loaded |
|---|---|---|
| Repo-wide rules | `AGENTS.md` / `.github/copilot-instructions.md` | Always (`chat.useAgentsMdFile`) |
| Rules for part of the code | `.github/instructions/*.instructions.md` with `applyTo:` | When matching files are in play |
| Skills | `.github/skills/`, `.agents/skills/`, `.claude/skills/` | When the task matches |
| Slash commands | `.github/prompts/*.prompt.md` | When typed |
| MCP servers | `.vscode/mcp.json` | When agent mode starts |

AGENTS.md cannot import files; links in it are only hints.

### Sources
- [GitHub customization library](https://docs.github.com/en/copilot/tutorials/customization-library)
- [awesome-copilot](https://awesome-copilot.github.com/)

## Skills

### What to show
- Install Google's skills; the same GCP task with and without them.

### Sources
- [google/skills](https://github.com/google/skills)
- [Announcement](https://cloud.google.com/blog/topics/developers-practitioners/level-up-your-agents-announcing-googles-official-skills-repository)
- [Google Cloud docs: cross-product agent skills](https://docs.cloud.google.com/docs/devtools/cross-product-agent-skills)
- [Tutorial](https://dev.to/googleai/google-cloud-skills-tutorial-the-complete-guide-to-ai-powered-cloud-operations-13d9)
- [GitHub docs: about agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)

## MCP

### What to show
- ADK docs through mcpdoc, so the agent writes ADK code from real docs:
```json
{
  "servers": {
    "adk-docs": {
      "command": "uvx",
      "args": ["--from", "mcpdoc", "mcpdoc",
               "--urls", "AgentDevelopmentKit:https://adk.dev/llms.txt",
               "--transport", "stdio"]
    }
  }
}
```
- BigQuery MCP only inside Vista, if allowed (Vista cannot be reached from the laptop).

### Sources
- [ADK: Coding with AI](https://adk.dev/tutorials/coding-with-ai/)
- [google/mcp](https://github.com/google/mcp)
- [Supported products](https://docs.cloud.google.com/mcp/supported-products)
- [BigQuery MCP server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp)

## Spec first, then code

### What to show
- Proposal, review, implementation: KCT's OpenSpec flow.
