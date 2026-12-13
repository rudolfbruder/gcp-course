"""Episode 15: two agents in a row. The first writes, the second reviews.

output_key saves an agent's answer in the session state; {draft} puts it into the next instruction.
Run from episodes/15-multi-agent:  adk run pipeline_agent
"""
from google.adk.agents import LlmAgent, SequentialAgent

writer = LlmAgent(
    name="writer",
    model="gemini-2.5-flash",
    instruction="Write a short, friendly paragraph about the topic the user gives.",
    output_key="draft",
)

reviewer = LlmAgent(
    name="reviewer",
    model="gemini-2.5-flash",
    instruction="Improve this paragraph: make it clearer and shorter. Paragraph:\n{draft}",
    output_key="final",
)

root_agent = SequentialAgent(name="pipeline_agent", sub_agents=[writer, reviewer])
