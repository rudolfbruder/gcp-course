# 4. Data: Cloud Storage and BigQuery

Files in a bucket, then a small project tracker in BigQuery.

## Cloud Storage from Python

### Goal
List a bucket, download a file, upload results.

### What to show
- Browse buckets in the Workbench sidebar.
- `google-cloud-storage`: list, download, upload.
- Bucket location (EU).

## BigQuery from Python

### Goal
Build a tiny project tracker in BigQuery: tables made by clicking, rows added with plain SQL,
then the same from Python. No public datasets: we use the dataset we were given (we may not
create datasets).

### What to show
- **Create tables in the console**: dataset, Create table, Empty table, Add field.
- **INSERT from Jupyter** with `client.query(sql)`: Jupyter only sends the SQL, BigQuery runs it.
  (`%%bigquery` cells are a shortcut that needs the extra package `bigquery-magics`.)
- **BigQuery in the Workbench sidebar**: browse, preview, "Copy code for DataFrame".
- `bigquery.Client()` with no login (episode 3).
- Read into pandas; add and change rows from Python with **query parameters** (`@name`), never
  by pasting values into SQL.
- No automatic ids in BigQuery: next id = biggest id + 1 (fine for a course, not for many users).
- Later: tables as SQL migrations (KCT: `database/migrations/` and `./kct.sh migrate`).

### Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Read in this order:

1. [`01_cloud_storage.ipynb`](01_cloud_storage.ipynb): list, upload, download.
2. [`02_create_tables.md`](02_create_tables.md): create `course_projects` and `course_tasks` by clicking in the console (or with the SQL shown there).
3. [`03_bigquery.ipynb`](03_bigquery.ipynb): insert rows, read them into a DataFrame, add a project with parameters, mark a task done, start over; `%%bigquery` explained.
