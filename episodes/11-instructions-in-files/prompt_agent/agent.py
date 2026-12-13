"""Episode 11: the instruction lives in a Markdown file, reviewed and versioned like code.

Run from episodes/11-instructions-in-files:  adk run prompt_agent
"""
from pathlib import Path

from google.adk.agents import Agent

PROMPTS = Path(__file__).resolve().parent.parent / "prompts"

root_agent = Agent(
    name="prompt_agent",
    model="gemini-2.5-flash",
    instruction=(PROMPTS / "prompt_agent.md").read_text(encoding="utf-8"),
)
