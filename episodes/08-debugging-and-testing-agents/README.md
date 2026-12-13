# 8. Debugging and testing agents

See what the agent does (`adk web`), and test it without the cloud.

## Debugging with adk web

### What to show
- The trace view, tool calls, events. KCT: `./kct.sh agent-web`.

### Check before recording
- Can `adk web` open a port in Workbench?

## Testing agents without the cloud

### What to show
- Fake AI answers (KCT: `tests/fixtures/fake_ai/`), deterministic tests.
- Why this lets you code on the laptop, where Vista cannot be reached.
