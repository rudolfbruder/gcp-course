# 9. A plain Gemini call without ADK

## Goal
Call Gemini directly before using a framework, so viewers see what ADK adds.

## What to show
- `google-genai` with `vertexai=True`, no API key (machine identity).
- Structured JSON output with a pydantic model.

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_gemini_call.py`](01_gemini_call.py): One call to Gemini. Needs `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (episodes 05, 06).
2. [`02_structured_output.py`](02_structured_output.py): Builds on step 1: the answer as a pydantic object.
