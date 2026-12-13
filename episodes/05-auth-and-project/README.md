# 5. Auth and project setup

## Goal
Answer: when my code calls Google Cloud, who is calling, and where?

Every call needs three things:
1. **Identity**: your user or a service account.
2. **Project**: whose resources, who pays.
3. **Region**: where the data and models run (for example `europe-west4`).

## Application Default Credentials (ADC)
Code contains no keys:
```python
from google.cloud import bigquery
client = bigquery.Client()   # ADC finds the identity
```
Order in which the libraries look:
1. `GOOGLE_APPLICATION_CREDENTIALS` pointing to a key file (avoid in a bank).
2. User login saved by `gcloud auth application-default login` (laptop).
3. The machine's service account from the metadata server (**Workbench**).

## Service account versus user login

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

## Project
- Holds resources and billing; Vista probably gives one project per environment.
- `bigquery.Client(project="my-vista-project")`, but better from configuration (episode 06).

## Region
- Banks keep data in the EU: `europe-west4` (Netherlands) or `europe-west1` (Belgium).
- Matters for BigQuery datasets (query in the data's location), buckets, and Gemini:
```python
from google import genai
client = genai.Client(vertexai=True, project="my-vista-project", location="europe-west4")
```

## Video flow (10 minutes)
1. Diagram: code, ADC, machine identity, IAM roles, project resources.
2. Live: `gcloud auth list` and the `google.auth.default()` cell.
3. Live: a query that works, then a dataset without access; explain the 403.
4. Set project and region, one Gemini call in `europe-west4`.
5. Rules: no key files, no personal login in jobs, region from configuration.

## Check before recording
- Does Vista run Workbench as a service account or as your own user?
- Which region does ING require?

## Examples

Needs episodes: 03 (packages).

Read in this order:

1. [`01_whoami.py`](01_whoami.py): Who the Python libraries think you are (Application Default Credentials).
2. [`02_whoami.sh`](02_whoami.sh): Who `gcloud` thinks you are. Compare with step 1: they can differ on a laptop.
