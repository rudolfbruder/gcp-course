"""Episode 04: run the agent from Python (a script or a notebook), without adk run.

In a notebook, skip asyncio.run and write: await ask("Hello!")
"""
import asyncio

from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai import types

load_dotenv()
from hello_agent.agent import root_agent  # noqa: E402  (after load_dotenv, so the settings are there)


async def ask(question: str) -> str:
    runner = InMemoryRunner(agent=root_agent, app_name="course")
    session = await runner.session_service.create_session(app_name="course", user_id="me")
    message = types.Content(role="user", parts=[types.Part(text=question)])
    async for event in runner.run_async(user_id="me", session_id=session.id, new_message=message):
        if event.is_final_response():
            return event.content.parts[0].text
    return ""


if __name__ == "__main__":
    print(asyncio.run(ask("Hello! What can you do?")))
