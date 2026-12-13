# 6. Secrets and configuration

## Goal
Settings and secrets live outside the code, so the same code runs on the laptop, in Vista and in
tests, and no secret leaks.

## Configuration versus secret

| | Configuration | Secret |
|---|---|---|
| Example | Project ID, bucket, region, model | API key, password, service account key |
| If it leaks | Mostly harmless | Someone acts as you or as ING |
| Where | `.env`, environment variables | Secret Manager, or nowhere (episode 05) |

In Vista most secrets disappear: the machine already has an identity.

## The official way of handling environment variables
There is no single official way. The rule is [12-factor: config in the environment](https://12factor.net/config).
- **Python**: `os.environ` (standard library); `python-dotenv` loads `.env`; `pydantic-settings` gives
  typed settings that fail early:
```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="KCT_")
    bucket: str
    project_id: str = ""
    vertex_location: str = "europe-west4"

settings = Settings()   # fails if bucket is missing
```
- **Google's own names**, read by the libraries:
```
GOOGLE_CLOUD_PROJECT=my-vista-project
GOOGLE_CLOUD_LOCATION=europe-west4
GOOGLE_GENAI_USE_VERTEXAI=TRUE
```
- **ADK** loads `.env` from the agent's folder (`adk run`, `adk web`).
- **Cloud Run**: `gcloud run deploy ... --set-env-vars KCT_BUCKET=... --set-secrets KEY=secret-name:latest`.
- **Workbench**: no special mechanism. Use a `.env` file in the project; `%env NAME=value` only for
  quick tests.

## `.env` and `.env.example` (KCT pattern)
- `.env.example` in git: every setting with a comment and safe defaults.
- `.env` never in git: real values. `cp .env.example .env`.
- KCT reads it in one place (`app/Support/config.py`); notebooks never read `os.environ` themselves.

## Secret Manager
```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = "projects/my-vista-project/secrets/partner-api-key/versions/latest"
api_key = client.access_secret_version(name=name).payload.data.decode()
```
Access through IAM, versions, rotation, audit log.

## Why keys never go into notebooks or git
- Notebook outputs are saved in the `.ipynb` file.
- Git keeps history forever; the only fix is to rotate the key.
- Client data in outputs is a data breach.

## Guardrails in KCT
1. `.gitignore` keeps out `.env`, keys, logs, documents.
2. `tests/Feature/test_repository_hygiene.py` fails if `.env`, `*.key`, `*credentials*.json`,
   documents, or notebooks with outputs are committed.
3. Clear All Outputs before committing a notebook.

## Video flow (10 minutes)
1. Configuration versus secret; why Vista needs few secrets.
2. `.env.example` to `.env`, `load_dotenv`, `os.environ["..."]` fails loudly.
3. One secret from Secret Manager (if Vista allows).
4. Bad example: fake key printed in a notebook, visible in the `.ipynb`; Clear All Outputs.
5. Hygiene test failing with a fake `.env` staged; `.gitignore`.

Use only obviously fake values on video (`GOOGLE_API_KEY=fake-key-for-demo`).

## Check before recording
- Does ING allow Secret Manager, or use its own vault?

## Examples

Needs episodes: 05 (login).

Read in this order:

1. [`01_with_dotenv.py`](01_with_dotenv.py): The simplest way: `.env` into `os.environ`. Needs the root `.env`.
2. [`02_settings.py`](02_settings.py): The same settings, typed and checked at start (pydantic-settings).
3. [`03_read_secret.py`](03_read_secret.py): A secret from Secret Manager. Needs the identity from episode 05 and a secret in the project.
