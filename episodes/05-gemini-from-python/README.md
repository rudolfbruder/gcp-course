# 5. Gemini from Python

First a clean call to the Gemini web API, with nothing but `requests`. Then the same with Google's
package `google-genai`, to show what the package does for us.

## Goal
Viewers see what really goes over the wire (a URL, a token, JSON), and why we use the package
anyway. ADK (episode 8) is built on the same package.

## What to show
- **Part 1, plain web API:** an access token from our identity (episode 3), the URL built from
  project, region and model, a JSON body, the raw JSON answer, digging out the text, JSON output
  with a hand-written schema. The same call with `curl`.
- **Part 2, `google-genai`:** the same question in one line, then the benefits:
  - login, URL, region and token renewal handled for us;
  - structured output into a checked pydantic object;
  - typed options (`system_instruction`, `temperature`, ...);
  - streaming;
  - a chat that keeps its history;
  - counting tokens before sending;
  - clear errors (`errors.APIError`).
- The comparison table at the end of part 2.
- No API key anywhere: Vertex AI uses the identity of the Workbench machine.

## Examples

Read in this order:

1. [`01_raw_api_call.ipynb`](01_raw_api_call.ipynb): Gemini as a plain web API with `requests` (and `curl`).
2. [`02_google_genai_package.ipynb`](02_google_genai_package.ipynb): the same with `google-genai`, then its benefits, and a comparison table.
