# 9. A plain Gemini call without ADK

## Goal
Call Gemini directly before using a framework, so viewers see what ADK adds.

## What to show
- `google-genai` with `vertexai=True`, no API key (machine identity).
- Structured JSON output with a pydantic model.

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`gemini.ipynb`](gemini.ipynb): a plain call, then structured output into a pydantic object.
