# 9. A plain Gemini call without ADK

## Goal
Call Gemini directly before using a framework, so viewers see what ADK adds.

## What to show
- `google-genai` with `vertexai=True`, no API key (machine identity).
- Structured JSON output with a pydantic model.

## Examples

- [`gemini_call.py`](gemini_call.py)
- [`structured_output.py`](structured_output.py)
