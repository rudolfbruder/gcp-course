# 19. MCP

## What to show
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

## Sources
- [ADK: Coding with AI](https://adk.dev/tutorials/coding-with-ai/)
- [google/mcp](https://github.com/google/mcp)
- [Supported products](https://docs.cloud.google.com/mcp/supported-products)
- [BigQuery MCP server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp)
