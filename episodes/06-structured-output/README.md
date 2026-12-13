# 6. Structured JSON output

Answers that code can read: always the same fields, with the right types.

## Goal
Viewers know the three levels (JSON in the prompt, JSON mode, a schema), use a pydantic class as
the schema, and check the answer before trusting it.

## What to show
- **JSON in the prompt only:** fences and extra sentences break `json.loads`.
- **JSON mode** (`response_mime_type="application/json"`): always valid JSON, but the keys are
  still the model's choice.
- **A schema** (`response_schema=` a pydantic class): exactly our fields and types;
  `response.parsed` is an object (`answer.result` is an `int`).
- **A real example:** meeting notes into tasks for the project tracker (episode 4): lists,
  nested objects, `Literal` for fixed values, `Optional` for missing values, `temperature=0`.
- From objects to a DataFrame in one line, ready for BigQuery.
- **Checking:** `response.parsed` is `None` when the answer does not fit; pydantic shows exactly
  what is wrong (no AI needed for that demo).
- The schema guarantees the shape, not the truth.

## Examples

Read in this order:

1. [`01_structured_output.ipynb`](01_structured_output.ipynb): from prompt-only JSON to a schema, the meeting-notes example, and checks.
