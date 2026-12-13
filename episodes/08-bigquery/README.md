# 8. BigQuery from Python

## Goal
Build a tiny project tracker in BigQuery: tables made by clicking, rows added with plain SQL,
then the same from Python. No public datasets: we use the dataset we were given (we may not
create datasets).

## What to show
- **Create tables in the console**: dataset, Create table, Empty table, Add field.
- **INSERT from Jupyter** with `client.query(sql)`: Jupyter only sends the SQL, BigQuery runs it.
  (`%%bigquery` cells are a shortcut that needs the extra package `bigquery-magics`.)
- **BigQuery in the Workbench sidebar**: browse, preview, "Copy code for DataFrame".
- `bigquery.Client()` with no login (episode 05).
- Read into pandas; add and change rows from Python with **query parameters** (`@name`), never
  by pasting values into SQL.
- No automatic ids in BigQuery: next id = biggest id + 1 (fine for a course, not for many users).
- Later: tables as SQL migrations (KCT: `database/migrations/` and `./kct.sh migrate`).

## Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

## Examples

Needs episodes: 05, 06.

Read in this order:

1. [`01_create_tables.md`](01_create_tables.md): Create `course_projects` and `course_tasks` by clicking in the console (or with the SQL shown there).
2. [`02_insert_rows.ipynb`](02_insert_rows.ipynb): Add projects and tasks with SQL from notebook cells (`client.query`), read them back into a DataFrame, and start over if needed.
3. [`03_list_projects.py`](03_list_projects.py): The same read from a Python script, with `client.query()`.
4. [`04_add_project.py`](04_add_project.py): Add a project from Python, with query parameters.
5. [`05_finish_task.py`](05_finish_task.py): Change a row: mark a task as done.

At the end, delete the two `course_` tables in the console (open the table, **Delete**). The dataset stays.
