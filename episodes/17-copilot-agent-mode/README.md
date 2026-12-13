# 17. Copilot agent mode basics

## What to show
- `AGENTS.md`, `.github/copilot-instructions.md`, path-scoped
  `.github/instructions/*.instructions.md` with `applyTo:`.
- KCT's `AGENTS.md` and `.ai/guidelines/`.

## How files bind in Copilot (VS Code)

| What | Where | Loaded |
|---|---|---|
| Repo-wide rules | `AGENTS.md` / `.github/copilot-instructions.md` | Always (`chat.useAgentsMdFile`) |
| Rules for part of the code | `.github/instructions/*.instructions.md` with `applyTo:` | When matching files are in play |
| Skills | `.github/skills/`, `.agents/skills/`, `.claude/skills/` | When the task matches |
| Slash commands | `.github/prompts/*.prompt.md` | When typed |
| MCP servers | `.vscode/mcp.json` | When agent mode starts |

AGENTS.md cannot import files; links in it are only hints.

## Sources
- [GitHub customization library](https://docs.github.com/en/copilot/tutorials/customization-library)
- [awesome-copilot](https://awesome-copilot.github.com/)
