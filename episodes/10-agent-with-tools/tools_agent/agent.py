"""Episode 10: an agent with tools. Tools are plain Python functions.

The model reads the function name, the parameters and the docstring to decide when to call it.
Run from episodes/10-agent-with-tools:  adk run tools_agent
"""
from datetime import date

from google.adk.agents import Agent

FAKE_RATES = {"USD": 1.08, "GBP": 0.85, "CZK": 25.2}   # fake data for the demo


def get_exchange_rate(currency: str) -> dict:
    """Return how many units of the currency one euro buys today.

    Args:
        currency: A three-letter currency code, for example USD.
    """
    code = currency.upper()
    if code not in FAKE_RATES:
        return {"status": "error", "message": f"No rate for {code}."}
    return {"status": "ok", "currency": code, "rate": FAKE_RATES[code]}


def today() -> str:
    """Return today's date in the format YYYY-MM-DD."""
    return date.today().isoformat()


root_agent = Agent(
    name="tools_agent",
    model="gemini-2.5-flash",
    instruction="You help with currency questions. Use the tools for rates and dates; never guess a rate.",
    tools=[get_exchange_rate, today],
)
