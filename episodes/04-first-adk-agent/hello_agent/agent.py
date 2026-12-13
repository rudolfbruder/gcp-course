"""Episode 04: the smallest ADK agent.

Run it from the folder episodes/04-first-adk-agent:
    adk run hello_agent      # chat in the terminal
    adk web                  # chat in the browser
ADK reads hello_agent/.env (copy .env.example there).
"""
from google.adk.agents import Agent

root_agent = Agent(
    name="hello_agent",
    model="gemini-2.5-flash",
    description="A friendly assistant for the course.",
    instruction="You are a friendly assistant. Answer in short, simple English.",
)
