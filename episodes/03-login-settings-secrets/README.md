# 3. Login, project, settings and secrets

Who the code runs as, in which project and region, and where settings and secrets live.

## Auth and project setup

### Goal
Answer: when my code calls Google Cloud, who is calling, and where?

Every call needs three things:
1. **Identity**: your user or a service account.
2. **Project**: whose resources, who pays.
3. **Region**: where the data and models run (for example `europe-west4`).

### Application Default Credentials (ADC)
Code contains no keys:
```python
from google.cloud import bigquery
client = bigquery.Client()   # ADC finds the identity
```
Order in which the libraries look:
1. `GOOGLE_APPLICATION_CREDENTIALS` pointing to a key file (avoid in a bank).
2. User login saved by `gcloud auth application-default login` (laptop).
3. The machine's service account from the metadata server (**Workbench**).

### Service account versus user login

| | User login | Service account |
|---|---|---|
| Who | You (ING account) | Technical identity, `name@project.iam.gserviceaccount.com` |
| For | Own work, exploring | Machines, jobs, deployed apps |
| Permissions | Your personal roles | Only what the job needs |
| Audit log | Your name | The service account |

Check who you are:
```python
import google.auth
credentials, project = google.auth.default()
print(project)
print(getattr(credentials, "service_account_email", "user login"))
```
```bash
gcloud auth list
gcloud config list
```
A "403 Permission denied" almost always means a missing IAM role, not wrong code.

### Project
- Holds resources and billing; Vista probably gives one project per environment.
- `bigquery.Client(project="my-vista-project")`, but better from configuration (episode 3).

### Region
- Banks keep data in the EU: `europe-west4` (Netherlands) or `europe-west1` (Belgium).
- Matters for BigQuery datasets (query in the data's location), buckets, and Gemini:
```python
from google import genai
client = genai.Client(vertexai=True, project="my-vista-project", location="europe-west4")
```

### Video flow (10 minutes)
1. Diagram: code, ADC, machine identity, IAM roles, project resources.
2. Live: `gcloud auth list` and the `google.auth.default()` cell.
3. Live: a query that works, then a dataset without access; explain the 403.
4. Set project and region, one Gemini call in `europe-west4`.
5. Rules: no key files, no personal login in jobs, region from configuration.

### Check before recording
- Does Vista run Workbench as a service account or as your own user?
- Which region does ING require?

## Secrets and configuration

### Goal
Settings and secrets live outside the code, so the same code runs on the laptop, in Vista and in
tests, and no secret leaks.

### Configuration versus secret

| | Configuration | Secret |
|---|---|---|
| Example | Project ID, bucket, region, model | API key, password, service account key |
| If it leaks | Mostly harmless | Someone acts as you or as ING |
| Where | `.env`, environment variables | Secret Manager, or nowhere (episode 3) |

In Vista most secrets disappear: the machine already has an identity.

### The official way of handling environment variables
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
- **Workbench**: no special mechanism. Use a `.env` file in the project; `%env NAME=value` only for
  quick tests.

### `.env` and `.env.example` (KCT pattern)
- `.env.example` in git: every setting with a comment and safe defaults.
- `.env` never in git: real values. `cp .env.example .env`.
- KCT reads it in one place (`app/Support/config.py`); notebooks never read `os.environ` themselves.

### Secret Manager
```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = "projects/my-vista-project/secrets/partner-api-key/versions/latest"
api_key = client.access_secret_version(name=name).payload.data.decode()
```
Access through IAM, versions, rotation, audit log.

### Why keys never go into notebooks or git
- Notebook outputs are saved in the `.ipynb` file.
- Git keeps history forever; the only fix is to rotate the key.
- Client data in outputs is a data breach.

### Guardrails in KCT
1. `.gitignore` keeps out `.env`, keys, logs, documents.
2. `tests/Feature/test_repository_hygiene.py` fails if `.env`, `*.key`, `*credentials*.json`,
   documents, or notebooks with outputs are committed.
3. Clear All Outputs before committing a notebook.

### Video flow (10 minutes)
1. Configuration versus secret; why Vista needs few secrets.
2. `.env.example` to `.env`, `load_dotenv`, `os.environ["..."]` fails loudly.
3. One secret from Secret Manager (if Vista allows).
4. Bad example: fake key printed in a notebook, visible in the `.ipynb`; Clear All Outputs.
5. Hygiene test failing with a fake `.env` staged; `.gitignore`.

Use only obviously fake values on video (`GOOGLE_API_KEY=fake-key-for-demo`).

### Check before recording
- Does ING allow Secret Manager, or use its own vault?

## Examples

Read in this order:

1. [`01_auth.ipynb`](01_auth.ipynb): identity and project from Python and from `gcloud`; what a 403 means.
2. [`02_settings_and_secrets.ipynb`](02_settings_and_secrets.ipynb): `.env` with python-dotenv, typed settings, a secret from Secret Manager.
